"""Preparação offline de avatar. Nenhuma chamada de rede."""
import argparse, json, hashlib, wave, subprocess, sys, math
from pathlib import Path
def save(p,x):
 p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf8')
def analyze(a):
 import cv2,imageio_ffmpeg
 src=a.video
 out=a.saida
 data=json.loads(a.transcricao.read_text(encoding='utf-8-sig'))
 if hashlib.sha256(src.read_bytes()).hexdigest()!=data['sha256']:raise ValueError('Transcrição não corresponde ao vídeo')
 cap=cv2.VideoCapture(str(src))
 prev=None;last=-10;frames=[];i=0;fps=cap.get(cv2.CAP_PROP_FPS)
 while True:
  ok,img=cap.read()
  if not ok:break
  t=cap.get(cv2.CAP_PROP_POS_MSEC)/1000 or i/fps
  small=cv2.resize(img,(96,96),interpolation=cv2.INTER_AREA)
  delta=0 if prev is None else sum(cv2.mean(cv2.absdiff(prev,small))[:3])/3
  if t-last>=2 or (delta>24 and t-last>.25):
   file=f'frame-{i:07}.jpg'
   if not cv2.imwrite(str(out/file),img):raise IOError(file)
   frames.append(dict(frame=i,segundo=round(t,3),arquivo=file,mudanca=round(delta,2)))
   last=t
  prev=small;i+=1
 cap.release()
 if not i:raise ValueError('sem vídeo')
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',str(src),'-map','0:a:0','-ac','1','-ar','16000',str(out/'referencia.wav')],check=True)
 (out/'copy.txt').write_text(' '.join(s['texto'] for s in data['segmentos']),encoding='utf8')
 save(out/'mapa.json',dict(lidos=i,amostras=frames,segmentos=data['segmentos']))
 print(i,'quadros,',len(frames),'imagens')
def batch(a):
 spec=json.loads(a.plano.read_text(encoding='utf-8-sig'))
 items=spec['variantes']
 def norm(s):return ' '.join(s.casefold().split())
 if not items or not all(norm(spec[k]) for k in ('body','cta')):raise ValueError('plano incompleto')
 for k in ('avatar','hook','voz'):
  values={norm(v[k]) for v in items}
  if '' in values or (k!='voz' and len(values)!=len(items)):raise ValueError('revisar '+k)
 rows=[]
 for i,v in enumerate(items,1):
  text='\n'.join([v['hook'],spec['body'],spec['cta']])
  rows.append(dict(id=f'v{i:03}',avatar=v['avatar'],voz=v['voz'],copy=text,status='planejado'))
 save(a.saida/'fila.json',rows)
def split(a):
 import numpy as np
 with wave.open(str(a.audio),'rb') as w:
  rate=w.getframerate()
  if w.getnchannels()!=1 or w.getsampwidth()!=2:raise ValueError('use WAV mono PCM16')
  audio=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2')
 size=int(rate*a.limite)
 if size<rate or not len(audio):raise ValueError('limite ou áudio inválido')
 step=max(1,rate//100)
 blocks=audio[:len(audio)//step*step].reshape(-1,step).astype(float)
 quiet=np.sqrt(np.mean(blocks**2,axis=1))<32768*10**(a.db/20)
 edges=np.diff(np.r_[0,quiet,0])
 pauses=[(x+y)//2*step for x,y in zip(np.where(edges==1)[0],np.where(edges==-1)[0]) if y-x>=8]
 start=0;cuts=[]
 while len(audio)-start>size:
  target=start+(len(audio)-start)/math.ceil((len(audio)-start)/size)
  options=[p for p in pauses if start+size*.32<p<=start+size and len(audio)-p>rate*.35]
  if not options:raise ValueError(f'Sem pausa segura após {start/rate:.2f}s. Regrave com pausas ou ajuste --db.')
  end=min(options,key=lambda p:abs(target-p));cuts.append((start,end));start=end
 cuts.append((start,len(audio)))
 rows=[]
 for i,(x,y) in enumerate(cuts,1):
  f=f'take-{i:03}.wav'
  with wave.open(str(a.saida/f),'wb') as w:
   w.setparams((1,2,rate,0,'NONE','not compressed'));w.writeframes(audio[x:y].tobytes())
  rows.append(dict(arquivo=f,inicio=x/rate,fim=y/rate,duracao=(y-x)/rate))
 save(a.saida/'takes.json',rows)
 print(len(rows),'takes')
def local(a):
 root=a.sadtalker.resolve()
 cmd=[str(a.python.resolve()),str(root/'inference.py'),'--cpu','--still','--preprocess','full','--source_image',str(a.foto.resolve()),'--driven_audio',str(a.audio.resolve()),'--result_dir',str(a.saida.resolve())]
 save(a.saida/'comando.json',cmd)
 if a.executar:subprocess.run(cmd,cwd=root,check=True)
p=argparse.ArgumentParser()
sub=p.add_subparsers(required=True)
for name,func,keys in [('analisar',analyze,'video transcricao'),('lote',batch,'plano'),('dividir',split,'audio'),('local',local,'sadtalker foto audio')]:
 q=sub.add_parser(name);q.set_defaults(func=func)
 for k in keys.split()+['saida']:q.add_argument(k,type=Path)
 if name=='dividir':
  q.add_argument('--limite',type=float,required=True);q.add_argument('--db',type=float,default=-38)
 if name=='local':
  q.add_argument('--python',type=Path,default=Path(sys.executable));q.add_argument('--executar',action='store_true')
if __name__=='__main__':
 a=p.parse_args();a.saida.mkdir(parents=True,exist_ok=False);a.func(a)
