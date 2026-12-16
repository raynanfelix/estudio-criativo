import argparse, json, os, hashlib
from pathlib import Path
def main():
 p=argparse.ArgumentParser()
 p.add_argument("origem",type=Path)
 p.add_argument("saida",type=Path)
 p.add_argument("--modelo",default="small")
 p.add_argument("--idioma",default="auto")
 p.add_argument("--cache")
 p.add_argument("--threads",type=int,default=4)
 p.add_argument("--lote",type=int,default=1)
 a=p.parse_args()
 import av,numpy as np
 def decode(file):
  with av.open(str(file)) as c:
   if not c.streams.audio:return np.zeros(16000,dtype=np.float32)
   res=av.AudioResampler(format="fltp",layout="mono",rate=16000)
   chunks=[x.to_ndarray().flatten() for frame in c.decode(audio=0) for x in res.resample(frame)]
   chunks.extend(x.to_ndarray().flatten() for x in res.resample(None))
   return np.concatenate(chunks)
 from faster_whisper import WhisperModel,BatchedInferencePipeline
 m=WhisperModel(a.modelo,device='cpu',compute_type='int8',cpu_threads=a.threads,download_root=a.cache)
 if a.lote>1:m=BatchedInferencePipeline(model=m)
 a.saida.mkdir(exist_ok=True,parents=True)
 files=sorted([f for f in a.origem.iterdir() if f.suffix.lower() in ['.mp4','.mov','.mkv','.wav','.mp3','.webm','.m4a']],key=lambda x:x.stat().st_size) if a.origem.is_dir() else [a.origem]
 for f in files:
  out=a.saida/(f.name+'.json')
  with f.open('rb') as h:digest=hashlib.file_digest(h,'sha256').hexdigest()
  if out.exists() and json.loads(out.read_text(encoding='utf8')).get('sha256')==digest:continue
  print(f.name,flush=True)
  options={'batch_size':a.lote} if a.lote>1 else {}
  ss,info=m.transcribe(decode(f),language=None if a.idioma=='auto' else a.idioma,word_timestamps=True,vad_filter=True,beam_size=1,condition_on_previous_text=False,**options)
  r={'sha256':digest,'arquivo':f.name,'idioma':info.language,'duracao':round(info.duration,2),'modelo':a.modelo,'segmentos':[]}
  txt=a.saida/(f.name+'.txt')
  with txt.open('w',encoding='utf8') as h:
   for s in ss:
    r['segmentos'].append(dict(inicio=round(s.start,3),fim=round(s.end,3),texto=s.text.strip(),palavras=[dict(palavra=w.word.strip(),inicio=round(w.start,3),fim=round(w.end,3),p=round(w.probability,2)) for w in s.words or []]))
    print('[%02d:%02d] %s'%(s.start//60,s.start%60,s.text.strip()),file=h,flush=True)
  out.write_text(json.dumps(r,ensure_ascii=False),encoding='utf8')
  print(info.language,info.duration,len(r['segmentos']),flush=True)
if __name__=='__main__':main()

