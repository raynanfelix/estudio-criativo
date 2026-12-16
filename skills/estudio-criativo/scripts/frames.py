import cv2,numpy as np,sys,os,json
from pathlib import Path
def save(path,img):
 cv2.imencode(".jpg",img)[1].tofile(str(path))
def analyze(f,d):
 d.mkdir(parents=True,exist_ok=True)
 v=cv2.VideoCapture(str(f));fps=v.get(5);i=0;prev=None;diff=[];sheet=[]
 while True:
  ok,x=v.read()
  if not ok:break
  thumb=cv2.resize(x,(108,192),interpolation=cv2.INTER_LINEAR)
  if prev is not None:diff.append(round(float(cv2.absdiff(prev,thumb).mean()),2))
  prev=thumb
  cv2.putText(thumb,str(i),(2,184),0,.42,(0,255,245),1,cv2.LINE_AA)
  sheet.append(thumb)
  if i%30==0:save(str(d/f'f{i}.jpg'),thumb)
  i+=1
  if len(sheet)==100:
   save(str(d/f'strip{i-100}.jpg'),np.vstack([np.hstack(sheet[j:j+10]) for j in range(0,100,10)]));sheet=[]
 if sheet:
  n=len(sheet);sheet.extend([np.zeros_like(thumb)]*(100-n))
  save(str(d/f'strip{i-n}.jpg'),np.vstack([np.hstack(sheet[j:j+10]) for j in range(0,100,10)]))
 (d/'deltas.json').write_text(json.dumps(dict(fps=fps,frames=i,diff=diff)))
 print(f,i,fps,sorted(range(1,i),key=lambda j:-diff[j-1])[:14],flush=True)
if __name__=='__main__':
 f=Path(sys.argv[1]);d=Path(sys.argv[2])
 if f.is_file():analyze(f,d)
 else:
  for p in f.glob('*.mp4'):analyze(p,d/p.stem)

