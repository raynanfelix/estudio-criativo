"""Build an offline storyboard from authorized local stills and an edit map."""
import argparse,base64,html,io,json,math
from pathlib import Path
from PIL import Image,ImageOps

def esc(value):
    return html.escape(str(value))

def image(folder, name):
    path=(folder/name).resolve()
    if not path.is_relative_to(folder.resolve()):
        raise ValueError("Use imagens na pasta do plano ou subpastas")
    with Image.open(path) as im:
        im=ImageOps.exif_transpose(im)
        im.thumbnail((840,840))
        data=io.BytesIO()
        im.convert("RGB").save(data,format="JPEG",quality=88)
    return base64.b64encode(data.getvalue()).decode()

def build(path):
    plan=json.loads(path.read_text(encoding="utf-8-sig"))
    mode=plan["modo"].casefold()
    if mode not in ("fast","studio","cinema") or not plan["cenas"]:
        raise ValueError("Modo ou cenas inválidos")
    last=0
    cards=[]
    for i,c in enumerate(plan["cenas"],1):
        a,b=float(c["de"]),float(c["ate"])
        if not all(map(math.isfinite,[a,b])) or a<0 or abs(a-last)>.002 or b<=a:
            raise ValueError(f"Intervalo inválido ou lacuna na cena {i}")
        last=b
        imgs=c["quadros"]
        if not isinstance(imgs,list) or not imgs:
            raise ValueError(f"Faltam quadros na cena {i}")
        if mode=="cinema" and c.get("critica") and len(imgs)<3:
            raise ValueError(f"Cena crítica {i} requer preparação, ápice e consequência")
        fields=["acao","camera","som","origem"]
        if mode!="fast":fields+=["gatilho","transicao"]
        if mode=="cinema":fields+=["luz","fisica"]
        if any(not isinstance(c.get(k),str) or not c[k].strip() for k in fields):
            raise ValueError(f"Cena {i} requer {fields}")
        frames="".join(f'<img alt="Cena {i}, quadro {j}" src="data:image/jpeg;base64,{image(path.parent,n)}">' for j,n in enumerate(imgs,1))
        notes="".join(f"<dt>{label}</dt><dd>{esc(c[k])}</dd>" for k,label in zip(fields,["Ação","Câmera","Som","Origem","Gatilho","Transição","Luz","Física"]))
        cards.append(f'<article><b>{i:02d} &nbsp; / &nbsp; {a:.2f} – {b:.2f} s</b><section>{frames}</section><dl>{notes}</dl></article>')
    return """<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{background:#11181c;color:#faf8ef;font:16px/1.45 system-ui;margin:4vw}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:20px}article{background:#1c282f;border-radius:16px;padding:18px;break-inside:avoid}b,dt{color:#b8ecbc}section{display:flex;gap:5px;margin:16px 0}img{object-fit:contain;width:0;flex:1;height:clamp(180px,28vh,330px);background:#101618}dl{display:grid;grid-template-columns:auto 1fr;gap:8px 14px}dd{margin:0;overflow-wrap:anywhere}h1{line-height:1.12}@media print{body,article,dt,b{background:white;color:black}main{display:block}}</style>""" + f"<title>{esc(plan['titulo'])}</title><b>ESTÚDIO CRIATIVO / {mode.upper()} · {last:.2f} s</b><h1>{esc(plan['titulo'])}</h1><main>{''.join(cards)}</main></html>"

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("plano",type=Path)
    p.add_argument("saida",type=Path)
    args=p.parse_args()
    content=build(args.plano)
    with args.saida.open("x",encoding="utf8") as f:f.write(content)
