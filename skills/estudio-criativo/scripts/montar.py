"""Montagem por intervalos locais. Cenas e legendas usam o relógio da edição final."""
import argparse,json,subprocess,shutil,tempfile
from pathlib import Path
def ff():
 if shutil.which('ffmpeg'):return 'ffmpeg'
 import imageio_ffmpeg
 return imageio_ffmpeg.get_ffmpeg_exe()
def clock(t):
 x=round(t*100);return f'{x//360000}:{x//6000%60:02}:{x//100%60:02}.{x%100:02}'
def captions(manifest,w,h):
 size=int(min(w,h)*.061)
 style=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Voz,Arial,{size},&H00FFFFFF,&H00FFFFFF,&H00151515,&H77000000,-1,0,0,0,100,100,0,0,1,{max(1,size*.065)},1,2,{int(w*.11)},{int(w*.11)},{int(h*.20)},1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
 last=0
 for a,b,line in manifest:
  if a<last or b<=a:raise ValueError('Legenda sobreposta ou vazia')
  last=b
  line=line.replace('\\','').replace('{','').replace('}','').replace('\n',' ')
  x,y=round(w/2),round(h*.80)
  style+=f'Dialogue: 0,{clock(a)},{clock(b)},Voz,,0,0,0,,{{\\move({x},{y+8},{x},{y},0,110)\\fad(45,45)}}{line}\n'
 return style
def main():
 p=argparse.ArgumentParser()
 p.add_argument('timeline',type=Path);p.add_argument('output',type=Path);p.add_argument('--rascunho',action='store_true')
 a=p.parse_args();root=a.timeline.resolve().parent
 j=json.loads(a.timeline.read_text(encoding='utf-8-sig'))
 if 'blocos' in j:
  from primitives import render_plano
  j['_raiz']=str(root)
  print('Plano declarativo detectado: renderizando por primitives (motion-graphics).')
  render_plano(j,output,a.rascunho)
  return
 output=a.output.resolve();output.parent.mkdir(parents=True,exist_ok=True)
 if output.exists():raise SystemExit('Destino já existe')
 w,h=j.get('tamanho',[1080,1920]);fps=j.get('fps',30)
 if a.rascunho:w,h=2*(w//4),2*(h//4)
 def file(n):
  path=(root/n).resolve()
  if not path.is_file():raise FileNotFoundError(path)
  return str(path)
 def fit(mode):
  if mode=='conter':return f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2'
  return f'scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}'
 cmd=[ff(),'-v','error','-n','-filter_complex_threads','2','-i',file(j['base'])]
 f=[];joins=[];length=0
 for i,(a0,b0) in enumerate(j['cortes']):
  if not 0<=a0<b0:raise ValueError('Corte inválido')
  length+=b0-a0
  f.extend([f"[0:v]trim=start={a0}:end={b0},setpts=PTS-STARTPTS,{fit(j.get('encaixe','cobrir'))},setsar=1,fps={fps}[v{i}]",f'[0:a]atrim=start={a0}:end={b0},asetpts=PTS-STARTPTS,aresample=48000[a{i}]'])
  joins.append(f'[v{i}][a{i}]')
 f.append(''.join(joins)+f'concat=n={len(joins)}:v=1:a=1[main][a]')
 prev='main';n=0
 for n,(start,end,name) in enumerate(j.get('apoios',[]),1):
  if not 0<=start<end<=length+.01:raise ValueError('Apoio fora da timeline')
  path=file(name)
  if Path(path).suffix.lower() in ['.png','.webp','.jpg','.jpeg']:cmd+=['-loop','1','-framerate',str(fps)]
  cmd+=['-t',str(end-start),'-i',path]
  f.extend([f'[{n}:v]{fit("cobrir")},setsar=1,fps={fps},setpts=PTS-STARTPTS+{start}/TB[clip{n}]',f"[{prev}][clip{n}]overlay=eof_action=pass:enable='between(t,{start},{end})'[mix{n}]"])
  prev=f'mix{n}'
 if j.get('sfx'):
  cmd+=['-i',file(j['sfx'])]
  f.append(f'[{n+1}:a]volume=0.16[sfx];[a][sfx]amix=inputs=2:duration=first:normalize=0[sum]')
  aud='sum'
 else:aud='a'
 f.append(f'[{aud}]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[voice]')
 with tempfile.TemporaryDirectory() as d:
  if j.get('legendas'):
   Path(d,'sub.ass').write_text(captions(j['legendas'],w,h),encoding='utf8')
   f.append(f'[{prev}]ass=sub.ass[sub]');prev='sub'
  Path(d,'filters.txt').write_text(';'.join(f))
  subprocess.run(cmd+['-/filter_complex','filters.txt','-map',f'[{prev}]','-map','[voice]','-c:v','libx264','-threads','3','-preset','veryfast','-pix_fmt','yuv420p','-crf','26' if a.rascunho else '17','-c:a','aac','-b:a','160k','-movflags','+faststart',str(output)],check=True,cwd=d)
if __name__=='__main__':main()

