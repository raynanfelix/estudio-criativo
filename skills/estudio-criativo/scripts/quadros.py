"""Gera contato visual e indicadores de mudança de cena sem APIs."""
import argparse, subprocess, shutil, hashlib, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops,ImageStat
def ffmpeg():
 if shutil.which('ffmpeg'):return 'ffmpeg'
 import imageio_ffmpeg
 return imageio_ffmpeg.get_ffmpeg_exe()
def study(f,d):
 target=d/(f.name+'.visual.json')
 with f.open('rb') as h:sha=hashlib.file_digest(h,'sha256').hexdigest()
 if target.exists() and json.loads(target.read_text(encoding='utf8'))['sha256']==sha:return
 w,h=108,192
 cmd=[ffmpeg(),'-loglevel','error','-threads','2','-i',str(f),'-vf',f'fps=4,scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2','-an','-f','rawvideo','-pix_fmt','rgb24','-']
 proc=subprocess.Popen(cmd,stdout=subprocess.PIPE)
 prev=None; cuts=[]; frames=[]; ticks=0
 while True:
  b=proc.stdout.read(w*h*3)
  if not b:break
  im=Image.frombytes('RGB',(w,h),b)
  if prev is not None:
   delta=ImageStat.Stat(ImageChops.difference(im,prev)).mean
   if sum(delta)/3>39 and (not cuts or ticks/4-cuts[-1]>=.5):cuts.append(ticks/4)
  if ticks%4==0:frames.append(im)
  prev=im;ticks+=1
 if proc.wait()!=0 or not frames:raise RuntimeError(f)
 n=40 if len(frames)>300 else 16
 take=list(dict.fromkeys(round(i*(len(frames)-1)/(n-1)) for i in range(n)))
 out=Image.new('RGB',(8*w,((len(take)+7)//8)*(h+15)))
 for j,i in enumerate(take):
  x,y=j%8*w,j//8*(h+15)
  out.paste(frames[i],(x,y));ImageDraw.Draw(out).text((x+2,y+h),f'{i//60}:{i%60:02}',fill='white')
 out.save(d/(f.name+'.jpg'),quality=87)
 target.write_text(json.dumps({'sha256':sha,'duracao_aprox':ticks/4,'mudancas_visuais_aprox':cuts,'amostras':take}),encoding='utf8')
 print(f.name,len(cuts),flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('origem',type=Path);a.add_argument('saida',type=Path);p=a.parse_args()
 p.saida.mkdir(parents=True,exist_ok=True)
 for f in sorted(p.origem.iterdir()) if p.origem.is_dir() else [p.origem]:
  if f.suffix.lower() in ['.mp4','.webm','.mov','.mkv']:study(f,p.saida)
