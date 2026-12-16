"""ElevenLabs with timestamps. Network write requires --gerar. No retries."""
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError
import os,sys,re,base64,json,argparse
def api(path,payload=None):
 key=os.environ.get("ELEVENLABS_API_KEY")
 if not key:raise SystemExit("Configure ELEVENLABS_API_KEY no ambiente local. Não cole a chave na conversa.")
 req=Request('https://api.elevenlabs.io/'+path,data=json.dumps(payload).encode() if payload else None,headers={'xi-api-key':key,'Content-Type':'application/json'})
 try:
  with urlopen(req,timeout=180) as r:return json.load(r)
 except HTTPError as err:raise SystemExit(f'ElevenLabs HTTP {err.code}. Confira a conta e o histórico antes de tentar de novo.')
def words(a):
 out=[];word=''
 for ch,start,end in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds'],strict=True):
  if ch.isspace():
   if word:out.append(dict(palavra=word,inicio=first,fim=last));word=''
  else:
   if not word:first=start
   word+=ch;last=end
 if word:out.append(dict(palavra=word,inicio=first,fim=last))
 return out
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--listar',action='store_true')
 p.add_argument('--texto',type=Path)
 p.add_argument('--voz')
 p.add_argument('--idioma')
 p.add_argument('--modelo',default='eleven_multilingual_v2')
 p.add_argument('--saida',type=Path)
 p.add_argument('--gerar',action='store_true')
 a=p.parse_args()
 if a.listar:
  cursor=''
  while True:
   from urllib.parse import urlencode
   data=api('v2/voices?'+urlencode({'page_size':50,**({'next_page_token':cursor} if cursor else {})}))
   for v in data['voices']:
    print(json.dumps({k:v.get(k) for k in ['voice_id','name','category','labels','preview_url']},ensure_ascii=False))
   if not data.get('has_more') or not data.get('next_page_token'):break
   cursor=data['next_page_token']
  return
 if not(a.texto and a.saida and re.fullmatch('[a-zA-Z0-9_-]+',a.voz or '')):p.error('--texto roteiro.txt --voz ID --saida trecho.mp3')
 text=a.texto.read_text(encoding='utf-8-sig').strip()
 if not text:raise SystemExit('Texto vazio')
 print(len(text),'caracteres, uma solicitação',a.modelo)
 if not a.gerar:return
 dest=a.saida
 if dest.suffix.lower()!='.mp3' or dest.exists() or dest.with_suffix('.json').exists():raise SystemExit('Escolha novo nome .mp3')
 dest.parent.mkdir(parents=True,exist_ok=True)
 payload={'text':text,'model_id':a.modelo}
 if a.idioma:payload['language_code']=a.idioma
 data=api(f'v1/text-to-speech/{a.voz}/with-timestamps',payload)
 dest.write_bytes(base64.b64decode(data['audio_base64']))
 align=data.get('normalized_alignment') or data.get('alignment')
 if not align:raise SystemExit('MP3 salvo. Use transcrever.py para alinhar.')
 w=words(align)
 if not w:raise SystemExit('MP3 salvo sem tempos. Transcreva localmente.')
 dest.with_suffix('.json').write_text(json.dumps({'segmentos':[dict(inicio=w[0]['inicio'],fim=w[-1]['fim'],texto=text,palavras=w)]},ensure_ascii=False),encoding='utf8')
if __name__=='__main__':main()
