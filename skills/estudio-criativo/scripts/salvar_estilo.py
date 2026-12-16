"""Grava uma ficha pessoal separada da biblioteca comum."""
import argparse,json,re,hashlib
from pathlib import Path
def main():
 p=argparse.ArgumentParser()
 p.add_argument('identificador');p.add_argument('ficha',type=Path);p.add_argument('--fonte',type=Path);p.add_argument('--pasta',type=Path,default=Path(__file__).resolve().parents[1]/'meus estilos')
 a=p.parse_args()
 if not re.fullmatch('[a-z0-9][a-z0-9-]{0,55}',a.identificador):raise SystemExit('Use slug simples')
 fields=['nome','quando','abertura','ritmo','composicao','tipografia','transicoes','som','evitar','adaptacao']
 data=json.loads(a.ficha.read_text(encoding='utf-8-sig'))
 if not all(isinstance(data.get(k),str) and data[k].strip() for k in fields):raise SystemExit('Campos necessários: '+', '.join(fields))
 d=a.pasta;d.mkdir(exist_ok=True,parents=True)
 name=a.identificador+'.md';file=d/name
 fingerprint=''
 if a.fonte:
  with a.fonte.open('rb') as f:fingerprint=hashlib.file_digest(f,'sha256').hexdigest()
 with file.open('x',encoding='utf8') as h:
  h.write('# '+data['nome']+'\n\n'+'\n\n'.join('## '+k.title()+'\n'+data[k] for k in fields[1:]))
  if fingerprint:h.write('\n\nOrigem SHA-256 '+fingerprint)
 with (d/'indice.md').open('a',encoding='utf8') as h:h.write(f"\n- [{data['nome']}]({name}) — {data['quando']}\n")
 print(file)
if __name__=='__main__':main()
