"""Prepare a private, resumable Flow queue. No network or generation."""
import argparse,hashlib,json,math,re
from pathlib import Path
def compile_plan(source,dest):
 data=json.loads(source.read_text(encoding='utf-8-sig'))
 rows=[];ids=set();seen=set()
 for item in data['takes']:
  key=item['id']
  if not re.fullmatch('[a-zA-Z0-9_-]{1,60}',key) or key.lower() in ids:raise ValueError('ID inválido ou repetido')
  ids.add(key.lower())
  path=(source.parent/item['imagem']).resolve()
  if not path.is_relative_to(source.parent.resolve()) or path.suffix.lower() not in ('.jpg','.png','.webp','.jpeg') or not path.is_file():raise ValueError('Imagem fora do projeto ou ausente')
  duration=float(item['segundos'])
  if not math.isfinite(duration) or duration<=0:raise ValueError('Duração inválida')
  direction=item['acao'].strip();speech=item['fala'].strip()
  if not direction or not speech:raise ValueError('Fala e ação obrigatórias')
  prompt=f"{data['formato']}, {duration:g}s. {data['continuidade']} {direction} Fala exata em {data['idioma']}, com sincronismo labial: «{speech}» Voz limpa. Sem música, narração extra, texto ou legendas."
  imagehash=hashlib.sha256(path.read_bytes()).hexdigest()
  fingerprint=hashlib.sha256((imagehash+prompt).encode()).hexdigest()
  if fingerprint in seen:raise ValueError('Take idêntico. Reutilize o arquivo.')
  seen.add(fingerprint)
  rows.append(dict(id=key,imagem=item['imagem'],sha256=imagehash,prompt=prompt,chave=fingerprint,estado='preparado',projeto=None,custo=None,arquivo=None))
 if not rows:raise ValueError('Fila vazia')
 with dest.open('x',encoding='utf8') as out:json.dump(rows,out,ensure_ascii=False,indent=2)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('plano',type=Path);p.add_argument('fila',type=Path)
 args=p.parse_args();compile_plan(args.plano,args.fila)
