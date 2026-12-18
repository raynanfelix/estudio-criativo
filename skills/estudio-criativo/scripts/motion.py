"""Render 2D de camadas originais sobre narração. Coordenadas em pixels, tempo em segundos.

Modo plano: se o JSON tiver a chave "blocos" (plano declarativo timeline_plan.json,
esquema em references/visual-grammar.md), a renderização delega para primitives.render_plano.
"""
from pathlib import Path
import argparse,subprocess,math,shutil,json
from PIL import Image,ImageFont,ImageDraw
from montar import ff

def sample(keys,t):
 if t<=keys[0][0]:return keys[0][1:]
 for i,k in enumerate(keys[1:]):
  if t<=k[0]:
   a=keys[i];u=(t-a[0])/(k[0]-a[0])
   u=.5-.5*math.cos(u*math.pi)
   return [x+(y-x)*u for x,y in zip(a[1:],k[1:])]
 return keys[-1][1:]
def layer(o,folder):
 if 'imagem' in o:return Image.open(folder/o['imagem']).convert('RGBA')
 font=ImageFont.truetype(str(folder/o['fonte']),o.get('tamanho',68))
 text=o['texto']
 l,t,r,b=ImageDraw.Draw(Image.new('L',(1,1))).multiline_textbbox((0,0),text,font=font,align='center')
 im=Image.new('RGBA',(r-l+44,b-t+40));d=ImageDraw.Draw(im)
 if o.get('placa'):d.rounded_rectangle((0,0,im.width-1,im.height-1),radius=18,fill=o['placa'])
 d.multiline_text((22-l,20-t),text,font=font,fill=o.get('cor','white'),align='center')
 return im
def main():
 p=argparse.ArgumentParser()
 p.add_argument('cena',type=Path);p.add_argument('saida',type=Path);p.add_argument('--rascunho',action='store_true')
 args=p.parse_args();folder=args.cena.resolve().parent
 j=json.loads(args.cena.read_text(encoding='utf-8-sig'))
 if 'blocos' in j:
  from primitives import render_plano
  j['_raiz']=str(folder)
  render_plano(j,args.saida,args.rascunho)
  return
 if args.saida.exists():raise SystemExit('Destino existente')
 ratio=.5 if args.rascunho else 1
 fps=15 if args.rascunho else j.get('fps',30)
 w,h=[int(x*ratio)//2*2 for x in j['tamanho']]
 dur=j['duracao']
 layers=[(o,layer(o,folder)) for o in j['camadas']]
 for o,im in layers:
  keys=o['poses']
  if not keys or any(len(k)!=6 for k in keys) or any(a[0]>=b[0] for a,b in zip(keys,keys[1:])):raise ValueError('Cada pose deve ter 6 números e tempo crescente.')
 args.saida.parent.mkdir(exist_ok=True,parents=True)
 cmd=[ff(),'-loglevel','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-']
 if j.get('voz'):cmd+=['-i',str(folder/j['voz']),'-af','apad,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','160k']
 proc=subprocess.Popen(cmd+['-t',str(dur),'-c:v','libx264','-crf','25' if args.rascunho else '17','-threads','3','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',str(args.saida)],stdin=subprocess.PIPE)
 for frame in range(math.ceil(fps*dur)):
  t=frame/fps;canvas=Image.new('RGB',(w,h),j['fundo'])
  for o,src in layers:
   if t<o['inicio'] or t>=o['fim']:continue
   x,y,width,ang,alpha=sample(o['poses'],t)
   if alpha<=0 or width<1:continue
   im=src.resize((max(1,round(width*ratio)),max(1,round(width*ratio*src.height/src.width))),Image.Resampling.BILINEAR if args.rascunho else Image.Resampling.LANCZOS)
   if ang:im=im.rotate(ang,Image.Resampling.BICUBIC,expand=True)
   mask=im.getchannel('A')
   if alpha<1:mask=mask.point(lambda v:v*alpha)
   canvas.paste(im,(round(x*ratio-im.width/2),round(y*ratio-im.height/2)),mask)
  proc.stdin.write(canvas.tobytes())
 proc.stdin.close()
 if proc.wait():raise RuntimeError('Falha na renderização')
if __name__=='__main__':main()
