"""Flag technical video issues for review. Never certify creative quality."""
import argparse,json,math,re,shutil,subprocess
from pathlib import Path
import cv2

def inspect(path,duration=None,size=None,silent=False):
    cap=cv2.VideoCapture(str(path))
    fps=cap.get(5)
    if not cap.isOpened() or not math.isfinite(fps) or fps<=0:
        raise ValueError("Vídeo ou cadência inválida")
    w,h=int(cap.get(3)),int(cap.get(4))
    expected=int(cap.get(7))
    cap.release()
    ff=shutil.which("ffmpeg")
    if not ff:
        import imageio_ffmpeg
        ff=imageio_ffmpeg.get_ffmpeg_exe()
    proc=subprocess.run([ff,"-hide_banner","-nostdin","-nostats","-loglevel","info","-xerror","-i",str(path),"-map","0:v:0","-map","0:a:0?","-vf","blackdetect=d=0.16:pix_th=0.07,freezedetect=n=-55dB:d=1.5","-af","silencedetect=n=-48dB:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=8:print_format=json","-fps_mode","passthrough","-progress","pipe:1","-f","null","-"],capture_output=True,text=True,errors="replace")
    if proc.returncode:raise ValueError(proc.stderr[-900:])
    counts=re.findall(r"^frame=(\d+)",proc.stdout,re.M)
    frames=int(counts[-1]) if counts else 0
    if not frames:raise ValueError("Nenhum quadro decodificado")
    audio=re.search(r'\{\s*"input_i".*?\}',proc.stderr,re.S)
    values=json.loads(audio.group()) if audio else {}
    events=re.findall(r"(?:black_start|freeze_start|freeze_end|silence_start|silence_end):\s*-?[0-9.]+",proc.stderr)
    warnings=[]
    if expected>0 and frames!=expected:warnings.append("Divergência na contagem de quadros")
    if size and size!=f"{w}x{h}":warnings.append("Resolução diferente do plano")
    if duration is not None and abs(frames/fps-duration)>max(.05,1.5/fps):warnings.append("Conferir duração e cadência")
    if not silent and (not values or values["input_i"]=="-inf"):warnings.append("Áudio ausente ou sem nível mensurável")
    if values and float(values["input_tp"])>=0:warnings.append("Pico verdadeiro em 0 dBTP ou acima")
    return dict(arquivo=path.name,resolucao=f"{w}x{h}",fps=fps,quadros=frames,segundos_estimados=round(frames/fps,4),LUFS=values.get("input_i"),dBTP=values.get("input_tp"),alertas=warnings,eventos_para_revisar=events,revisao_visual_e_auditiva="pendente")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("video",type=Path)
    p.add_argument("--duracao",type=float)
    p.add_argument("--tamanho")
    p.add_argument("--sem-voz",action="store_true",help="Permitir arquivo sem áudio")
    p.add_argument("--saida",type=Path)
    a=p.parse_args()
    result=json.dumps(inspect(a.video,a.duracao,a.tamanho,a.sem_voz),indent=2,ensure_ascii=False)
    if a.saida:
        with a.saida.open("x",encoding="utf8") as f:f.write(result)
    else:print(result)
