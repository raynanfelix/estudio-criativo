"""Confere o planejamento UGC do kit antes do render Remotion."""
import json,sys
from pathlib import Path
def validate(plan):
 errors=[];last=0;kind=''
 for i,c in enumerate(plan['cenas'],1):
  t=c['tipo'];a=c['de'];b=c['ate']
  if abs(last-a)>.002 or b<=a:errors.append(f'{i}: lacuna, sobreposição ou duração inválida')
  if b-a>2.501:errors.append(f'{i}: mais de 2,5 s')
  if t not in ('avatar','motion','take'):errors.append(f'{i}: tipo inválido')
  if kind==t=='avatar':errors.append(f'{i}: avatar repetido')
  if t=='avatar' and c.get('sfx'):errors.append(f'{i}: efeito no retorno ao avatar')
  if t=='avatar' and not c.get('enquadre'):errors.append(f'{i}: defina enquadramento')
  if t=='motion' and not c.get('motion'):errors.append(f'{i}: falta composição')
  if t=='take' and not c.get('take',{}).get('arquivo'):errors.append(f'{i}: falta arquivo')
  last=b;kind=t
 if not plan['cenas'] or abs(last-plan['duracao'])>.002:errors.append('rever duração')
 return errors
if __name__=='__main__':
 e=validate(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig')))
 print('\n'.join(e) or 'Plano compatível com as regras de ritmo do kit.')
 sys.exit(bool(e))
