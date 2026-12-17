"""Gera faixa de efeitos para montar.py, mapa e alertas de caixas declaradas."""
import argparse,json,wave,math
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]/'assets'/'sfx'
SOUNDS={'pouso':'estalo','deslize':'ar','marco':'toque','clique':'clique','papel':'folha','virada':'virada','revelacao':'brilho','peso':'grave','agua':'gota','fim':'sino'}
def build(plan,out):
 rate=48000
 dur=float(plan['duracao'])
 if not 0<dur<=600:raise ValueError('Use capítulos de até 600 segundos')
 w,h=plan['tamanho']
 safe=plan['segura']
 if not (0<=safe[0]<safe[2]<=w and 0<=safe[1]<safe[3]<=h):raise ValueError('Área segura inválida')
 warnings=[];track=np.zeros(round(rate*dur),dtype=np.float32);rows=[];last=-10
 for b in plan.get('caixas',[]):
  x,y,r,d=b['xyxy']
  if not (safe[0]<=x<r<=safe[2] and safe[1]<=y<d<=safe[3]):warnings.append('Fora da área: '+b['nome'])
 for e in sorted(plan['eventos'],key=lambda x:x['t']):
  t=float(e['t']);kind=e['gesto'];name=SOUNDS[kind];gain=float(e.get('ganho_db',-4))
  if not (0<=t<dur and -60<=gain<=0):raise ValueError(e)
  with wave.open(str(ROOT/(name+'.wav')),'rb') as f:
   if f.getparams()[:3]!=(1,2,rate):raise ValueError(name)
   a=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype('f')/32768
  if t-last<.18:warnings.append(f'{t:.3f}s efeitos próximos, revise')
  last=t
  # Pico do som no impacto. Para deslize, t marca o início do movimento.
  pos=round(t*rate)-(0 if kind=='deslize' else int(np.argmax(abs(a))))
  if pos<0 or pos+len(a)>len(track):warnings.append(f'{t:.3f}s cauda ou ataque limitado')
  i=max(pos,0);j=min(len(track),pos+len(a))
  track[i:j]+=a[i-pos:j-pos]*10**(gain/20)
  rows.append(dict(t=t,gesto=kind,arquivo=name+'.wav',ganho_db=gain,motivo=e['motivo']))
 fade=min(240,len(track)//2)
 if fade:
  track[:fade]*=np.linspace(0,1,fade);track[-fade:]*=np.linspace(1,0,fade)
 track*=.90/max(.90,float(np.max(abs(track))))
 out.mkdir(parents=True,exist_ok=False)
 with wave.open(str(out/'gestos.wav'),'wb') as f:
  f.setparams((1,2,rate,0,'NONE','not compressed'));f.writeframes((track*32767).astype('<i2').tobytes())
 (out/'mapa.json').write_text(json.dumps(dict(eventos=rows,alertas=warnings),ensure_ascii=False,indent=2),encoding='utf8')
 print(len(rows),warnings)
def sheets(video,out):
 import cv2
 cap=cv2.VideoCapture(str(video));n=0;nextsec=0
 while True:
  ok,im=cap.read()
  if not ok:break
  t=cap.get(cv2.CAP_PROP_POS_MSEC)/1000 or n/cap.get(cv2.CAP_PROP_FPS)
  n+=1
  if t+.0001<nextsec:continue
  h,w=im.shape[:2];scale=min(240/w,300/h)
  frame=cv2.resize(im,(round(w*scale),round(h*scale)),interpolation=cv2.INTER_AREA)
  k=nextsec%12
  if not k:board=np.zeros((3*328,4*240,3),np.uint8)
  y=k//4*328;x=k%4*240+(240-frame.shape[1])//2
  board[y:y+frame.shape[0],x:x+frame.shape[1]]=frame
  cv2.putText(board,f'{t:.2f}s',(x,y+318),0,.55,(255,255,255),1,cv2.LINE_AA)
  path=out/f'prancha-{nextsec//12+1:03}.jpg'
  nextsec+=1
  if k==11 and not cv2.imwrite(str(path),board):raise IOError(path)
 cap.release()
 if not n:raise ValueError('Vídeo indisponível')
 if nextsec%12 and not cv2.imwrite(str(path),board):raise IOError(path)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('plano',type=Path);p.add_argument('saida',type=Path);p.add_argument('--video',type=Path)
 args=p.parse_args();build(json.loads(args.plano.read_text(encoding='utf-8-sig')),args.saida)
 if args.video:sheets(args.video,args.saida)
