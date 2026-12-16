"""Sinaliza lacunas de transcrição para revisão por escuta."""
import json,argparse
from pathlib import Path
def auditar(file):
 d=json.loads(file.read_text(encoding='utf-8-sig'))
 words=[w for s in d['segmentos'] for w in s['palavras']]
 if not words:return {'arquivo':file.name,'alerta':'sem palavras'}
 end=0; gaps=[];long=[];low=0
 for w in words:
  a,b=w['inicio'],w['fim']
  if a-end>(1.5 if end else .65):gaps.append([end,a])
  if b-a>1.6 or b<a:long.append([a,b])
  if w.get('p',1)<.55:low+=1
  end=b
 if d.get('duracao',end)-end>1.5:gaps.append([end,d['duracao']])
 return dict(arquivo=file.name,palavras=len(words),inicio=words[0]['inicio'],fim=end,lacunas=gaps,tempos_atipicos=long,baixa_confianca=low)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('fonte',type=Path);a=p.parse_args()
 files=[a.fonte] if a.fonte.is_file() else sorted(x for x in a.fonte.glob('*.json') if not x.name.endswith('.visual.json') and 'segmentos' in json.loads(x.read_text(encoding='utf-8-sig')))
 print(json.dumps([auditar(x) for x in files],ensure_ascii=False))
