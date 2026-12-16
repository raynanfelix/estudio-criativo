"""Converte alinhamento em legendas editáveis, incluindo após cortes."""
from pathlib import Path
import argparse,json
def remap(data,cuts):
 words=[w for s in data['segmentos'] for w in s['palavras']]
 result=[];offset=0
 for cut,(a,b) in enumerate(cuts):
  if b<=a:raise ValueError("Duração de corte inválida")
  for w in words:
   if a<=(w['inicio']+w['fim'])/2<b:
    result.append({**w,"corte":cut,'inicio':round(offset+max(w['inicio']-a,0),3),'fim':round(offset+min(w['fim'],b)-a,3)})
  offset+=b-a
 return result
def group(words):
 frames=[];acc=[]
 def emit():
  if acc:
   start=acc[0]['inicio'];end=acc[-1]['fim']
   if end>start:
    if frames and frames[-1][1]>start:frames[-1][1]=start
    frames.append([start,end,' '.join(x['palavra'] for x in acc)])
   acc.clear()
 for w in words:
  if acc and (w.get('corte')!=acc[-1].get('corte') or w['inicio']-acc[-1]['fim']>.34 or len(acc)>=5 or len(w['palavra'])+sum(len(q['palavra'])+1 for q in acc)>27 or w['fim']-acc[0]['inicio']>2.1):emit()
  acc.append(w)
  if w['palavra'].endswith(('.','!','?',':')):emit()
 emit()
 for i,frame in enumerate(frames):
  limit=frames[i+1][0] if i+1<len(frames) else frame[1]
  frame[1]=max(frame[1],min(limit,frame[0]+.47))
 return [f for f in frames if f[1]>f[0]]
def stamp(t):
 x=round(t*1000)
 return f'{x//3600000:02}:{x//60000%60:02}:{x//1000%60:02},{x%1000:03}'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('dados',type=Path);p.add_argument('destino',type=Path);p.add_argument('--timeline',type=Path);a=p.parse_args()
 data=json.loads(a.dados.read_text(encoding='utf-8-sig'))
 if not data['segmentos']:raise SystemExit('Sem fala reconhecida. Verifique o áudio.')
 tl=json.loads(a.timeline.read_text(encoding='utf-8-sig')) if a.timeline else {'cortes':[[0,data['segmentos'][-1]['fim']]]}
 subs=group(remap(data,tl['cortes']))
 tl['legendas']=subs
 a.destino.parent.mkdir(exist_ok=True,parents=True)
 for ext in ['.json','.srt']:
  if a.destino.with_suffix(ext).exists():raise SystemExit('Escolha um prefixo novo')
 a.destino.with_suffix('.json').write_text(json.dumps(tl,ensure_ascii=False,indent=2),encoding='utf8')
 a.destino.with_suffix('.srt').write_text(''.join(f'{i}\n{stamp(x)} --> {stamp(y)}\n{s}\n\n' for i,(x,y,s) in enumerate(subs,1)),encoding='utf8')
