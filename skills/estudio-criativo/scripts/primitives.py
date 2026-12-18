"""Primitivas de motion graphics estilo After Effects para o Estúdio Criativo.

Curvas de aceleração reais (zero movimento linear), fundos em camadas, tipografia
cinética, cards flutuantes, UI callouts, filtros de post (CRT/halftone/duotone/grain),
transições dinâmicas e o renderizador do plano declarativo `timeline_plan.json`.
Direção: [visual-grammar](../references/visual-grammar.md). Acabamento: [clipagem medida](../references/clipagem-medida.md).

CLI:
    python primitives.py plano.json saida.mp4 [--rascunho] [--sem-audio] [--prancha prancha.jpg]
"""
from pathlib import Path
import argparse, math, shutil, subprocess, sys, json, tempfile
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ---------------------------------------------------------------- utilidades
def ff():
    if shutil.which('ffmpeg'):
        return 'ffmpeg'
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def hx(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

def ease_out_cubic(u):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3

def ease_out_back(u, s=1.70158):
    u = min(max(u, 0.0), 1.0)
    u -= 1
    return u * u * ((s + 1) * u + s) + 1

def ease_in_out_expo(u):
    u = min(max(u, 0.0), 1.0)
    if u in (0.0, 1.0):
        return u
    return 2 ** (10 * u - 10) / 2 if u < .5 else (2 - 2 ** (-10 * u + 10)) / 2

def ease_out_expo(u):
    u = min(max(u, 0.0), 1.0)
    return 1 if u == 1 else 1 - 2 ** (-10 * u)

CURVAS = {'out_cubic': ease_out_cubic, 'out_back': ease_out_back,
          'in_out_expo': ease_in_out_expo, 'out_expo': ease_out_expo}

def curva(nome):
    return CURVAS.get(nome, ease_out_cubic)

def amostra(keys, t, curva_nome='out_cubic'):
    """keys: [(t, valores...)] com tempo crescente; interpola pela curva escolhida."""
    if t <= keys[0][0]:
        return keys[0][1:]
    f = curva(curva_nome)
    for i, k in enumerate(keys[1:]):
        if t <= k[0]:
            a, b = keys[i], keys[i + 1]
            u = (t - a[0]) / (b[0] - a[0])
            return [x + (y - x) * f(u) for x, y in zip(a[1:], b[1:])]
    return keys[-1][1:]

FONTES = {'fina': ['ariali.ttf'], 'gigante': ['ariblk.ttf', 'impact.ttf'],
          'bold': ['arialbd.ttf'], 'script': ['BRUSHSCI.TTF', 'segoescb.ttf'],
          'regular': ['arial.ttf']}
_DIR_FONTE = Path('C:/Windows/Fonts')
_fc = {}
def fonte(kind, px):
    if px > 400: px = 400
    k = (kind, px)
    if k in _fc:
        return _fc[k]
    nomes = FONTES.get(kind, FONTES['regular'])
    for n in nomes:
        p = _DIR_FONTE / n
        if p.exists():
            _fc[k] = ImageFont.truetype(str(p), px)
            return _fc[k]
    _fc[k] = ImageFont.load_default()
    return _fc[k]

def camada_texto(txt, kind, px, cor, stroke_w=0, stroke_cor=(0, 0, 0), glow=None,
                 glow_raio=18, glow_ganho=1.2, italico=False, pad=80):
    f = fonte('fina' if italico else kind, px)
    tmp = Image.new('RGBA', (8, 8))
    bb = ImageDraw.Draw(tmp).textbbox((0, 0), txt, font=f, stroke_width=stroke_w)
    lay = Image.new('RGBA', (bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text((pad - bb[0], pad - bb[1]), txt, font=f, fill=cor + (255,),
           stroke_width=stroke_w, stroke_fill=stroke_cor + (255,))
    if glow:
        a = lay.split()[3].filter(ImageFilter.GaussianBlur(glow_raio))
        brilho = Image.new('RGBA', lay.size, hx(glow) + (0,))
        brilho.putalpha(a.point(lambda v: min(255, int(v * glow_ganho))))
        lay = Image.alpha_composite(brilho, lay)
    return lay

def sobrepor(canvas, lay, pos, alpha=1.0):
    if alpha <= 0:
        return
    if alpha < 1:
        lay = lay.copy()
        lay.putalpha(lay.split()[3].point(lambda v: int(v * alpha)))
    canvas.alpha_composite(lay, (int(pos[0] - lay.width / 2), int(pos[1] - lay.height / 2)))

# ---------------------------------------------------------------- fundos
def fundo_grid(size, base='#141414', linha='#2A2A2A', cruz='#5A5A5A', passo=72):
    w, h = size
    im = Image.new('RGB', size, hx(base))
    d = ImageDraw.Draw(im)
    lc, cc = hx(linha), hx(cruz)
    for x in range(passo // 2, w, passo):
        d.line([(x, 0), (x, h)], fill=lc, width=1)
    for y in range(passo // 2, h, passo):
        d.line([(0, y), (w, y)], fill=lc, width=1)
    for x in range(passo // 2, w, passo):
        for y in range(passo // 2, h, passo):
            d.line([(x - 5, y), (x + 5, y)], fill=cc, width=2)
            d.line([(x, y - 5), (x, y + 5)], fill=cc, width=2)
    return im

def fundo_gobo(size, base='#F5F1E8', sombra='#D8CDB8', faixas=5, angulo=30, suavidade=60):
    w, h = size
    im = Image.new('RGB', size, hx(base))
    mask = Image.new('L', size, 0)
    dm = ImageDraw.Draw(mask)
    passo = w / max(faixas, 1)
    for i in range(faixas):
        x0 = passo * i + passo * .45
        dm.polygon([(x0, -h), (x0 + passo * .35, -h), (x0 + passo * .35 + h * 2, h * 3), (x0 + h * 2, h * 3)], fill=150)
    mask = mask.rotate(angulo, expand=False, resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(suavidade))
    som = Image.new('RGB', size, hx(sombra))
    return Image.composite(som, im, mask)

def fundo_radial(size, dentro='#141414', fora='#050505'):
    w, h = size
    y, x = np.mgrid[0:h, 0:w]
    r = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2) / 1.15
    r = np.clip(r, 0, 1)
    din, dfo = np.array(hx(dentro), float), np.array(hx(fora), float)
    arr = (din[None, None, :] * (1 - r[..., None]) + dfo[None, None, :] * r[..., None]).astype(np.uint8)
    return Image.fromarray(arr, 'RGB')

def fundo_faixa_curva(size, base='#E5E5E5', faixa='#CFCFCF'):
    w, h = size
    im = Image.new('RGB', size, hx(base))
    d = ImageDraw.Draw(im)
    d.arc([-w, -h * .35, w * 2, h * 1.1], 180, 360, fill=hx(faixa), width=int(h * .30))
    return im

def fundo_regra(size, base='#F5F1E8', marca='#8A8A8A', lado='esq'):
    w, h = size
    im = Image.new('RGB', size, hx(base))
    d = ImageDraw.Draw(im)
    x = int(w * .06) if lado == 'esq' else int(w * .94)
    d.line([(x, 0), (x, h)], fill=hx(marca), width=2)
    for i, y in enumerate(range(0, h, 12)):
        c = hx(marca) if i % 5 == 0 else tuple(int(v * .6) for v in hx(marca))
        d.line([(x - 10, y), (x, y)], fill=c, width=1)
    return im

def fundo_bussola(size, base='#141414', linha='#3A3A3A', centro=None):
    w, h = size
    im = Image.new('RGB', size, hx(base))
    d = ImageDraw.Draw(im)
    c = centro or (w // 2, int(h * .42))
    r = int(min(w, h) * .38)
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=hx(linha), width=2)
    for a in range(0, 360, 6):
        rad = math.radians(a)
        rr = r - (14 if a % 30 else 26)
        d.line([(c[0] + r * math.cos(rad), c[1] + r * math.sin(rad)),
                (c[0] + rr * math.cos(rad), c[1] + rr * math.sin(rad))], fill=hx(linha), width=2)
    return im

def _bezier(p0, p1, p2, p3, n):
    ts = np.linspace(0, 1, n)
    pts = [(sum((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0] for t in [ti]),
            sum((1 - ti) ** 3 * p0[1] + 3 * (1 - ti) ** 2 * ti * p1[1] + 3 * (1 - ti) * ti ** 2 * p2[1] + ti ** 3 * p3[1])) for ti in ts]
    return [(int(px), int(py)) for px, py in pts]

def linhas_bezier(size, t, base='#0B0B0B', cor='#3D5A4C', n=3, vel=0.25):
    w, h = size
    im = Image.new('RGB', size, hx(base))
    d = ImageDraw.Draw(im)
    for i in range(n):
        desl = (t * vel + i / n) % 1.0
        p0, p3 = (-20, int(h * (.2 + .25 * i))), (w + 20, int(h * (.35 + .2 * i)))
        p1 = (int(w * (.15 + .3 * desl)), int(h * (.55 - .3 * i)))
        p2 = (int(w * (.6 - .3 * desl)), int(h * (.1 + .4 * i)))
        d.line(_bezier(p0, p1, p2, p3, 60), fill=hx(cor), width=2)
    return im

def compor_fundo(spec, size, t):
    tipo = spec.get('tipo', 'radial')
    params = {k: v for k, v in spec.items() if k not in ('tipo', 'sobre', 'alfa')}
    if tipo == 'grid':
        return fundo_grid(size, **params)
    if tipo == 'gobo':
        return fundo_gobo(size, **params)
    if tipo == 'radial':
        return fundo_radial(size, **params)
    if tipo == 'faixa_curva':
        return fundo_faixa_curva(size, **params)
    if tipo == 'regra':
        return fundo_regra(size, **params)
    if tipo == 'bussola':
        return fundo_bussola(size, **params)
    if tipo == 'linhas':
        return linhas_bezier(size, t, **params)
    return Image.new('RGB', size, hx(spec.get('base', '#111111')))

# ---------------------------------------------------------------- texto cinético
def texto_cinetico(spec, size, t, ini, dur=0.45):
    """Hierarquia: linha fina/itálica + palavra gigante com outer glow. Entrada out_back."""
    w, h = size
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    u = ease_out_back((t - ini) / dur) if dur > 0 else 1.0
    if u <= 0:
        return lay
    u = min(u, 1.0)
    pos = spec.get('pos', [w // 2, h // 2])
    palavra = spec.get('palavra')
    if palavra:
        px = spec.get('px', int(min(w, h) * .13))
        tl = camada_texto(palavra.upper(), spec.get('fonte', 'gigante'), px,
                          hx(spec.get('cor_palavra', '#FFFFFF')),
                          stroke_w=spec.get('stroke', 6), stroke_cor=hx(spec.get('stroke_cor', '#0A0A0A')),
                          glow=spec.get('glow'), glow_raio=spec.get('glow_raio', 22))
        tl = tl.resize((max(1, int(tl.width * (0.72 + 0.28 * u))), max(1, int(tl.height * (0.72 + 0.28 * u)))), Image.Resampling.BICUBIC)
        sobrepor(lay, tl, pos, alpha=u)
    fina = spec.get('linha_fina')
    if fina:
        pf = (pos[0], int(pos[1] - min(w, h) * .085))
        tf = camada_texto(fina, 'fina', spec.get('px_fina', int(min(w, h) * .042)),
                          hx(spec.get('cor_fina', '#DDDDDD')), italico=True)
        sobrepor(lay, tf, (pf[0], pf[1] - int((1 - u) * 16)), alpha=u)
    return lay

def caixa_figma(w, h, cor='#0D99FF', esp=3, dash=14):
    """Caixa de seleção estilo Figma: contorno tracejado + 8 alças nos cantos e meios."""
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = hx(cor)
    step = dash * 2
    for x in range(0, w, step):
        d.line([(x, 0), (min(x + dash, w), 0)], fill=c + (255,), width=esp)
        d.line([(x, h - esp), (min(x + dash, w), h - esp)], fill=c + (255,), width=esp)
    for y in range(0, h, step):
        d.line([(0, y), (0, min(y + dash, h))], fill=c + (255,), width=esp)
        d.line([(w - esp, y), (w - esp, min(y + dash, h))], fill=c + (255,), width=esp)
    r = 7
    for px in (0, w // 2, w - r * 2):
        for py in (0, h // 2, h - r * 2):
            d.rectangle([px, py, px + r * 2, py + r * 2], fill=(255, 255, 255, 255), outline=c + (255,), width=2)
    return lay

def bloco_solido(txt, cor_bloco='#FFD200', cor_texto='#111111', px=64, pad_x=26, pad_y=14):
    f = fonte('gigante', px)
    bb = ImageDraw.Draw(Image.new('RGBA', (8, 8))).textbbox((0, 0), txt, font=f)
    im = Image.new('RGBA', (bb[2] - bb[0] + pad_x * 2, bb[3] - bb[1] + pad_y * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, im.width - 1, im.height - 1], fill=hx(cor_bloco) + (255,))
    d.text((pad_x - bb[0], pad_y - bb[1]), txt, font=f, fill=hx(cor_texto) + (255,))
    return im

def contador(de, para, t, dur, fmt='{}'):
    u = ease_out_expo((t) / dur if dur > 0 else 1)
    val = de + (para - de) * u
    txt = fmt.format(int(round(val))) if float(val).is_integer() else fmt.format(round(val, 1))
    return txt

# ---------------------------------------------------------------- cards e UI
def cartao_flutuante(conteudo, t, ini, inclinacao=6, sombra_blur=22, sombra_off=(0, 16),
                     glow=None, flutuar=8, vel=0.9, entrada=0.4):
    """Card com sombra, inclinação, flutuação contínua e entrada com overshoot."""
    u = ease_out_back((t - ini) / entrada) if entrada > 0 else 1.0
    u = min(max(u, 0.02), 1.0)
    esc = 0.85 + 0.15 * u
    im = conteudo.resize((max(1, int(conteudo.width * esc)), max(1, int(conteudo.height * esc))), Image.Resampling.BICUBIC)
    if t - ini < entrada * 0.6:
        blur = Image.new('RGBA', im.size, (0, 0, 0, 0))
        blur.alpha_composite(im)
        blur = blur.filter(ImageFilter.GaussianBlur(6))
        im = Image.blend(blur, im, ease_out_cubic((t - ini) / (entrada * 0.6)))
    im = im.rotate(inclinacao + 1.5 * math.sin(t * vel), Image.Resampling.BICUBIC, expand=True)
    flut = int(flutuar * math.sin(t * vel * 2 * math.pi))
    sombra = Image.new('RGBA', (im.width + 80, im.height + 80), (0, 0, 0, 0))
    a = im.split()[3].filter(ImageFilter.GaussianBlur(sombra_blur)).point(lambda v: int(v * .55))
    almofa = Image.new('L', sombra.size, 0)
    almofa.paste(a, (40, 40))
    preta = Image.new('RGBA', sombra.size, (0, 0, 0, 255))
    preta.putalpha(almofa)
    base = preta
    if glow:
        ga = im.split()[3].filter(ImageFilter.GaussianBlur(20)).point(lambda v: min(255, int(v * 1.3)))
        padg = Image.new('L', sombra.size, 0)
        padg.paste(ga, (40, 40))
        g = Image.new('RGBA', sombra.size, hx(glow) + (0,))
        g.putalpha(padg)
        base = Image.alpha_composite(base, g)
    base.alpha_composite(im, (40, 40))
    return base, flut

def caixa_tracejada(rect, cor='#FFD200', fase=0.0, esp=3, dash=16):
    x0, y0, x1, y1 = rect
    w, h = x1 - x0, y1 - y0
    return caixa_figma_tracejada(w, h, cor, esp, dash, fase)

def caixa_figma_tracejada(w, h, cor, esp, dash, fase):
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = hx(cor) + (255,)
    off = int(fase * dash * 2) % (dash * 2)
    def tracejada(p0, p1):
        x0, y0 = p0; x1, y1 = p1
        if y0 == y1:
            x = x0 - off
            while x < x1:
                d.line([(max(x, x0), y0), (min(x + dash, x1), y0)], fill=c, width=esp)
                x += dash * 2
        else:
            y = y0 - off
            while y < y1:
                d.line([(x0, max(y, y0)), (x0, min(y + dash, y1))], fill=c, width=esp)
                y += dash * 2
    tracejada((0, 0), (w, 0)); tracejada((0, h - esp), (w, h - esp))
    tracejada((0, 0), (0, h)); tracejada((w - esp, 0), (w - esp, h))
    return lay

def cursor(tipo='cursor', clique=0.0, escala=1.0):
    S = int(90 * escala)
    lay = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    branco, preto = (255, 255, 255, 255), (20, 20, 20, 255)
    if tipo == 'cursor':
        pts = [(S * .15, S * .1), (S * .15, S * .75), (S * .38, S * .58), (S * .52, S * .88), (S * .64, S * .82), (S * .5, S * .54), (S * .78, S * .5)]
        d.polygon(pts, fill=branco, outline=preto)
        d.line(pts + [pts[0]], fill=preto, width=3)
    else:
        d.ellipse([S * .28, S * .12, S * .68, S * .52], fill=branco, outline=preto, width=4)
        d.rectangle([S * .28, S * .4, S * .68, S * .78], fill=branco, outline=preto, width=4)
        for i, x in enumerate((S * .2, S * .74)):
            d.rounded_rectangle([x, S * .5, x + S * .1, S * .8], 6, fill=branco, outline=preto, width=3)
        d.ellipse([S * .3, S * .78, S * .66, S * .94], fill=branco, outline=preto, width=3)
    if clique > 0:
        r = int(S * (.16 + .2 * ease_out_cubic(clique)))
        d.ellipse([S * .5 - r, S * .5 - r, S * .5 + r, S * .5 + r], outline=hx('#FFD200') + (255,), width=4)
    return lay

def ui_callout(spec, size, t, ini):
    """Caixa tracejada pulsante + linha de chamada + cursor/mão clicando no alvo."""
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    alvo = spec.get('alvo', [size[0] // 2, size[1] // 2])
    raio = spec.get('raio', 90)
    rect = (alvo[0] - raio, alvo[1] - raio, alvo[0] + raio, alvo[1] + raio)
    fase = (t * 0.9) % 1.0
    u = ease_out_cubic((t - ini) / 0.3) if t >= ini else 0.0
    if u <= 0:
        return lay
    box = caixa_tracejada(rect, cor=spec.get('cor', '#FFD200'), fase=fase, esp=spec.get('esp', 3))
    sobrepor(lay, box, (alvo[0], alvo[1]), alpha=u)
    linha = spec.get('linha')
    if linha:
        d = ImageDraw.Draw(lay)
        p1, p2 = linha[0], linha[1]
        c = hx(spec.get('cor', '#FFD200')) + (255,)
        meio = ((p1[0] + p2[0]) // 2, p1[1])
        d.line([p1, meio], fill=c, width=3)
        d.line([meio, (meio[0], p2[1])], fill=c, width=3)
        d.line([(meio[0] - 8, p2[1] - 10), (meio[0], p2[1]), (meio[0] + 8, p2[1] - 10)], fill=c, width=3)
    cli_u = (t - (ini + spec.get('clique_apos', 0.25))) / 0.35
    if spec.get('cursor', True) and cli_u >= 0:
        pos = spec.get('cursor_pos', (alvo[0] + raio * .5, alvo[1] + raio * .6))
        sobrepor(lay, cursor(spec.get('cursor_tipo', 'cursor'), min(cli_u, 1.0)), pos, alpha=u)
    txt = spec.get('rotulo')
    if txt:
        sobrepor(lay, camada_texto(txt, 'bold', spec.get('px_rotulo', 34), (255, 255, 255), stroke_w=4, stroke_cor=(10, 10, 10)), (alvo[0], alvo[1] - raio - 40), alpha=u)
    return lay

def parallax_cantos(specs, size, t, ini):
    """Elementos em paralaxe nos cantos: estrela 4 pontas, folha, nota, cubo."""
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for sp in specs:
        u = ease_out_cubic((t - ini - sp.get('atraso', 0)) / 0.4)
        if u <= 0:
            continue
        tipo = sp.get('tipo', 'estrela')
        px = sp.get('tam', 46)
        c = hx(sp.get('cor', '#FFD200'))
        pos = list(sp.get('pos', [60, 60]))
        drift = sp.get('drift', 10)
        pos[0] += int(drift * math.sin(t * 0.7 + pos[1]))
        pos[1] += int(drift * 0.6 * math.cos(t * 0.55))
        if tipo == 'estrela':
            r1, r2 = px, px * .38
            pts = []
            for i in range(8):
                a = math.pi / 4 * i - math.pi / 2
                r = r1 if i % 2 == 0 else r2
                pts.append((pos[0] + r * math.cos(a), pos[1] + r * math.sin(a)))
            d.polygon(pts, fill=c + (int(230 * u),))
        elif tipo == 'folha':
            d.ellipse([pos[0] - px, pos[1] - px * .45, pos[0] + px, pos[1] + px * .45], fill=c + (int(220 * u),))
            d.line([(pos[0] - px, pos[1]), (pos[0] + px, pos[1])], fill=(20, 20, 20, int(200 * u)), width=2)
        elif tipo == 'nota':
            d.ellipse([pos[0] - px * .3, pos[1], pos[0] + px * .3, pos[1] + px * .6], fill=c + (int(230 * u),))
            d.line([(pos[0] + px * .3, pos[1]), (pos[0] + px * .3, pos[1] - px)], fill=c + (int(230 * u),), width=4)
        elif tipo == 'cubo':
            s = px * .8
            d.polygon([(pos[0], pos[1] - s), (pos[0] + s * .9, pos[1] - s * .5), (pos[0], pos[1]), (pos[0] - s * .9, pos[1] - s * .5)], outline=c + (int(230 * u),), width=3)
            d.polygon([(pos[0] - s * .9, pos[1] - s * .5), (pos[0], pos[1]), (pos[0], pos[1] + s), (pos[0] - s * .9, pos[1] + s * .5)], fill=c + (int(90 * u),))
            d.polygon([(pos[0] + s * .9, pos[1] - s * .5), (pos[0], pos[1]), (pos[0], pos[1] + s), (pos[0] + s * .9, pos[1] + s * .5)], fill=c + (int(150 * u),))
    return lay

# ---------------------------------------------------------------- pós e transições
def fx_crt(frame, ganho=1.0):
    out = frame.astype(np.float32)
    out[::3, :, :] *= 0.82
    out[:, :, 2] = np.roll(out[:, :, 2], 2, axis=1)
    out[:, :, 0] = np.roll(out[:, :, 0], -2, axis=1)
    h, w = out.shape[:2]
    y, x = np.mgrid[0:h, 0:w]
    r = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
    out *= (1 - 0.25 * np.clip(r - .75, 0, 1))[..., None]
    return np.clip(out * ganho, 0, 255).astype(np.uint8)

def fx_halftone(frame, celula=6):
    g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    h, w = g.shape
    ys, xs = np.mgrid[0:h, 0:w]
    fase = ((xs % celula) - celula / 2) ** 2 + ((ys % celula) - celula / 2) ** 2
    raio = (celula / 2 - 1) ** 2
    pontos = (fase < raio * (g / 255.0)).astype(np.float32)
    escuro = (g < 60).astype(np.float32)
    mascara = np.clip(pontos + escuro, 0, 1)[..., None]
    return (frame * (0.35 + 0.65 * mascara)).astype(np.uint8)

def fx_duotone(frame, escuro='#1A0505', claro='#FF3B30'):
    g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    de, cl = np.array(hx(escuro), float), np.array(hx(claro), float)
    arr = (de[None, None, :] * (1 - g[..., None]) + cl[None, None, :] * g[..., None]).astype(np.uint8)
    return cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)

def fx_grain(frame, t, ganho=14):
    rng = np.random.default_rng(int(t * 1000) & 0xFFFF)
    ruido = rng.normal(0, ganho, frame.shape).astype(np.float32)
    return np.clip(frame.astype(np.float32) + ruido, 0, 255).astype(np.uint8)

def aplicar_post(frame, spec, t):
    if not spec:
        return frame
    tipo = spec.get('tipo')
    if tipo == 'crt':
        return fx_crt(frame, spec.get('ganho', 1.0))
    if tipo == 'halftone':
        return fx_halftone(frame, spec.get('celula', 6))
    if tipo == 'duotone':
        return fx_duotone(frame, spec.get('escuro', '#1A0505'), spec.get('claro', '#FF3B30'))
    if tipo == 'grain':
        return fx_grain(frame, t, spec.get('ganho', 14))
    return frame

def _blur_x(img, k):
    return cv2.blur(img, (k, 1))

def whip_pan(ant, prox, u, direcao=1, k=81):
    h, w = ant.shape[:2]
    desl = int(w * 1.1 * ease_in_out_expo(u)) * direcao
    a = _blur_x(np.roll(ant, -desl, axis=1), max(1, k))
    p = _blur_x(np.roll(prox, (w - desl) % w if direcao > 0 else (w + desl) % w, axis=1), max(1, k))
    m = int(k * (1 - abs(u - .5) * 2)) + 1
    m += (m + 1) % 2
    return _blend(a, p, ease_out_cubic(u))

def _blend(a, b, u):
    return (a.astype(np.float32) * (1 - u) + b.astype(np.float32) * u).astype(np.uint8)

def zoom_match(ant, prox, u):
    h, w = ant.shape[:2]
    def esc(im, f):
        s = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_LINEAR)
        y0 = (s.shape[0] - h) // 2; x0 = (s.shape[1] - w) // 2
        return s[y0:y0 + h, x0:x0 + w]
    return _blend(esc(ant, 1 + 0.25 * u), esc(prox, 1.3 - 0.3 * u), ease_out_cubic(u))

def flash_branco(ant, prox, u):
    pico = math.sin(u * math.pi)
    return _blend(_blend(ant, np.full_like(ant, 255), pico), prox, max(0, (u - .5) * 2))

def leak_overlay(size, t, cor='#FF8A00'):
    w, h = size
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = int(w * (.7 + .2 * math.sin(t))), int(h * (.25 + .1 * math.cos(t)))
    r = int(min(w, h) * .5)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=hx(cor) + (70,))
    return lay.filter(ImageFilter.GaussianBlur(120))

def transicao(ant, prox, u, tipo='corte', direcao=1):
    if ant is None or u >= 1:
        return prox
    if tipo == 'whip_esq':
        return whip_pan(ant, prox, u, -1)
    if tipo == 'whip_dir':
        return whip_pan(ant, prox, u, 1)
    if tipo == 'zoom':
        return zoom_match(ant, prox, u)
    if tipo == 'flash':
        return flash_branco(ant, prox, u)
    if tipo == 'leak':
        leak = cv2.cvtColor(np.array(leak_overlay(prox.shape[1::-1], u)), cv2.COLOR_RGBA2BGRA)
        rgb = leak[:, :, :3].astype(np.float32)
        a = leak[:, :, 3:4].astype(np.float32) / 255 * math.sin(u * math.pi)
        return np.clip(prox.astype(np.float32) * (1 - a) + rgb * a, 0, 255).astype(np.uint8)
    return prox

# ---------------------------------------------------------------- leitor de fonte
class Leitor:
    """Leitor sequencial por arquivo: busca por quadro índice, reabre só se voltar."""
    def __init__(self, path):
        self.path = path
        self.cap = cv2.VideoCapture(str(path))
        if not self.cap.isOpened():
            raise ValueError(f'Fonte ilegível: {path}')
        self.fps = self.cap.get(5) or 30
        self.idx = -1
    def quadro(self, src_t):
        alvo = int(round(src_t * self.fps))
        if alvo < self.idx:
            self.cap.release()
            self.cap = cv2.VideoCapture(str(self.path))
            self.idx = -1
        while self.idx < alvo:
            ok, fr = self.cap.read()
            if not ok:
                return None
            self.idx += 1
        return fr
    def fechar(self):
        self.cap.release()

# ---------------------------------------------------------------- compositor do plano
def bloco_em(plan, t):
    for b in plan.get('blocos', []):
        if b['start'] <= t < b['end']:
            return b
    return None

def legenda_bloco(b, t):
    """Legendas por bloco: [[ini_rel, fim_rel, texto], ...] no relógio do plano."""
    out = []
    for a, e, txt in b.get('legendas', []):
        if b['start'] + a <= t < b['start'] + e:
            out.append(txt)
    return ' '.join(out) if out else None

def render_quadro(plan, t, leitores, cache, anterior, size):
    b = bloco_em(plan, t)
    if b is None:
        return np.zeros((size[1], size[0], 3), np.uint8)
    local = t - b['start']
    # imagem base
    if b.get('fonte'):
        src_t = b['fonte'].get('inicio', 0) + local
        path = plan.get('fonte') or b['fonte'].get('arquivo')
        leitor = leitores.get(path) or leitores.setdefault(path, Leitor(Path(plan.get('_raiz', '.')) / path))
        fr = leitor.quadro(src_t)
        if fr is None:
            fr = np.zeros((size[1], size[0], 3), np.uint8)
        if fr.shape[1] != size[0] or fr.shape[0] != size[1]:
            fr = cv2.resize(fr, size, interpolation=cv2.INTER_AREA)
        base = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert('RGBA')
    else:
        base = Image.new('RGBA', size, hx(b.get('base', '#0B0B0B')) + (255,))
    layers = b.get('layers', {}) or {}
    # fundo declarado (substitui quando não há fonte; sobre o A-roll apenas se 'sobre')
    if layers.get('fundo') and (not b.get('fonte') or layers['fundo'].get('sobre')):
        fg = compor_fundo(layers['fundo'], size, t).convert('RGBA')
        alfa = layers['fundo'].get('alfa', 1.0)
        if alfa < 1:
            fg.putalpha(fg.split()[3].point(lambda v: int(v * alfa)))
        base = Image.alpha_composite(base, fg) if b.get('fonte') else fg
    canvas = base.copy()
    # texto cinético / legenda
    if layers.get('texto'):
        tx = layers['texto']
        if tx.get('legenda'):
            txt = legenda_bloco(b, t)
            if txt:
                sobrepor(canvas, camada_texto(txt, 'bold', int(min(size) * .052), (255, 255, 255),
                                             stroke_w=4, stroke_cor=(12, 12, 12)), (size[0] // 2, int(size[1] * .80)), alpha=1)
        else:
            lay = texto_cinetico(tx, size, t, b['start'], tx.get('dur', 0.45))
            canvas.alpha_composite(lay)
    # cartão/imagem flutuante
    if layers.get('cartao'):
        ca = layers['cartao']
        if 'imagem' in ca:
            key = ca['imagem']
            if key not in cache:
                cache[key] = Image.open(Path(plan.get('_raiz', '.')) / ca['imagem']).convert('RGBA')
            conteudo = cache[key]
        else:
            conteudo = bloco_solido(ca.get('titulo', ''), ca.get('cor', '#FFD200'), ca.get('cor_texto', '#111111'))
        card, flut = cartao_flutuante(conteudo, t, b['start'], inclinacao=ca.get('inclinacao', 6),
                                      glow=ca.get('glow'), flutuar=ca.get('flutuar', 8))
        sobrepor(canvas, card, ca.get('pos', [size[0] // 2, int(size[1] * .62)]))
    # ui callout
    if layers.get('ui_callout'):
        canvas.alpha_composite(ui_callout(layers['ui_callout'], size, t, b['start']))
    # parallax nos cantos
    if layers.get('parallax'):
        canvas.alpha_composite(parallax_cantos(layers['parallax'], size, t, b['start']))
    # textura global
    if layers.get('textura') == 'grain':
        arr = cv2.cvtColor(np.array(canvas.convert('RGB')), cv2.COLOR_RGB2BGR)
        canvas = Image.fromarray(cv2.cvtColor(fx_grain(arr, t, 10), cv2.COLOR_BGR2RGB))
    frame = cv2.cvtColor(np.array(canvas.convert('RGB')), cv2.COLOR_RGB2BGR)
    frame = aplicar_post(frame, b.get('post_fx'), t)
    # transição de entrada (primeiro trecho do bloco)
    tipo_tr = b.get('transition_in', 'corte')
    dur_tr = 0.22 if tipo_tr in ('flash', 'preto') else 0.3
    if tipo_tr not in (None, 'corte') and local < dur_tr:
        u = local / dur_tr
        if tipo_tr == 'preto':
            frame = (frame * ease_in_out_expo(u)).astype(np.uint8)
        else:
            frame = transicao(anterior, frame, u, tipo_tr)
    return frame

# ---------------------------------------------------------------- áudio
SFX = {'whoosh': ['ar.wav', 'virada.wav'], 'pop': ['toque.wav', 'clique.wav'],
       'hit': ['estalo.wav', 'grave.wav'], 'riser': ['brilho.wav', 'sino.wav'],
       'clique': ['clique.wav'], 'toque': ['toque.wav']}
GANHO_SFX = {'whoosh': 0.30, 'pop': 0.28, 'hit': 0.35, 'riser': 0.30, 'clique': 0.25, 'toque': 0.28}

def cmd_audio(plan, sfx_dir, video_tmp, saida):
    """Mux final: vídeo renderizado + voz contínua por blocos + SFX nos inícios de bloco."""
    fonte = plan.get('fonte')
    voz = plan.get('voz')
    src = voz or fonte
    if not src:
        return None
    raiz = Path(plan.get('_raiz', '.'))
    cmd = [ff(), '-y', '-i', str(raiz / src)]
    fc = []; outs = []; acc = 0.0; k = 0
    for b in plan['blocos']:
        dur_b = b['end'] - b['start']
        ini = b.get('voz', {}).get('inicio', acc)
        fc.append(f"[0:a]atrim={ini:.3f}:{ini + dur_b + 0.002:.3f},asetpts=PTS-STARTPTS,aresample=48000[av{k}]")
        outs.append(f'[av{k}]')
        acc += dur_b
        k += 1
    fc.append(''.join(outs) + f'concat=n={k}:v=0:a=1[voz]')
    total_in = 1
    mixes = ['[voz]']
    usados = {}
    for b in plan['blocos']:
        ev = b.get('sfx')
        if not ev:
            continue
        opcoes = SFX.get(ev)
        if not opcoes:
            continue
        n_uso = usados.get(ev, 0)
        if n_uso >= len(opcoes) * 3:
            continue
        nome = opcoes[n_uso % len(opcoes)]
        usados[ev] = n_uso + 1
        cmd += ['-i', str(Path(sfx_dir) / nome)]
        ms = int(b['start'] * 1000)
        fc.append(f"[{total_in}:a]volume={GANHO_SFX.get(ev, .3)},adelay={ms}|{ms},aresample=48000[s{total_in}]")
        mixes.append(f'[s{total_in}]')
        total_in += 1
    fc.append(''.join(mixes) + f'amix=inputs={len(mixes)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[mix]')
    cmd += ['-i', str(video_tmp)]
    dur = plan['blocos'][-1]['end']
    return cmd, fc, total_in, dur

# ---------------------------------------------------------------- render do plano
def render_plano(plan, saida, rascunho=False, sem_audio=False, prancha=None):
    size = tuple(plan.get('tamanho', [720, 1280]))
    ratio = .5 if rascunho else 1
    w, h = [int(x * ratio) // 2 * 2 for x in size]
    fps = 15 if rascunho else plan.get('fps', 30)
    dur = plan['blocos'][-1]['end']
    plan['_raiz'] = plan.get('_raiz', '.')
    saida = Path(saida)
    if saida.exists():
        raise SystemExit('Destino já existe')
    saida.parent.mkdir(parents=True, exist_ok=True)
    sfx_dir = Path(__file__).resolve().parent.parent / 'assets' / 'sfx'
    leitores, cache = {}, {}
    crf = '26' if rascunho else '17'
    mudo = saida.with_name(saida.stem + '_mudo.mp4')
    mudo.unlink(missing_ok=True)
    cmd = [ff(), '-loglevel', 'error', '-n', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{w}x{h}', '-r', str(fps), '-i', '-']
    proc = subprocess.Popen(cmd + ['-t', f'{dur:.3f}', '-c:v', 'libx264', '-crf', crf,
                                   '-threads', '3', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
                                   '-movflags', '+faststart', str(mudo)],
                            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    anterior = None
    quadros_prancha = []
    for frame in range(math.ceil(fps * dur)):
        t = frame / fps
        fr = render_quadro(plan, t, leitores, cache, anterior, (w, h))
        anterior = fr.copy()
        if prancha:
            for i, b in enumerate(plan['blocos']):
                if abs(t - (b['start'] + (b['end'] - b['start']) * 0.5)) < 1 / (2 * fps):
                    if not quadros_prancha or quadros_prancha[-1][0] != i:
                        quadros_prancha.append((i, fr))
        proc.stdin.write(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).tobytes())
    proc.stdin.close()
    if proc.wait():
        mudo.unlink(missing_ok=True)
        raise RuntimeError('Falha na renderização')
    for l in leitores.values():
        l.fechar()
    if prancha and quadros_prancha:
        gerar_prancha(quadros_prancha, prancha, w, h)
    audio = None if sem_audio else cmd_audio(plan, sfx_dir, mudo, saida)
    if audio is None:
        mudo.replace(saida)
        return saida
    cmd_a, fc, total_in, _ = audio
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf8') as arq_fc:
        arq_fc.write(';'.join(fc))
        caminho_fc = arq_fc.name
    try:
        r = subprocess.run(cmd_a + ['-/filter_complex', caminho_fc, '-map', f'{total_in}:v',
                                    '-map', '[mix]', '-t', f'{dur:.3f}', '-c:v', 'copy',
                                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(saida)],
                           capture_output=True, text=True)
        if r.returncode:
            mudo.replace(saida)
            raise RuntimeError('Falha no áudio: ' + r.stderr[-600:])
    finally:
        Path(caminho_fc).unlink(missing_ok=True)
    mudo.unlink(missing_ok=True)
    return saida

def gerar_prancha(pares, saida, w, h):
    cols = 3
    th = 360
    tw = int(th * w / h)
    linhas = []
    linha = []
    for i, (bi, fr) in enumerate(pares):
        img = cv2.resize(fr, (tw, th), interpolation=cv2.INTER_AREA)
        img = cv2.copyMakeBorder(img, 26, 4, 4, 4, cv2.BORDER_CONSTANT, value=(24, 24, 24))
        cv2.putText(img, f'bloco {bi + 1:02}', (6, 18), 0, 0.5, (240, 240, 240), 1, cv2.LINE_AA)
        linha.append(img)
        if len(linha) == cols:
            linhas.append(np.hstack(linha)); linha = []
    if linha:
        linha += [np.full((th + 30, tw + 8, 3), 24, np.uint8)] * (cols - len(linha))
        linhas.append(np.hstack(linha))
    cv2.imwrite(str(saida), np.vstack(linhas))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('plano', type=Path)
    p.add_argument('saida', type=Path)
    p.add_argument('--rascunho', action='store_true')
    p.add_argument('--sem-audio', action='store_true')
    p.add_argument('--prancha', type=Path)
    a = p.parse_args()
    plan = json.loads(a.plano.read_text(encoding='utf-8-sig'))
    plan['_raiz'] = str(a.plano.resolve().parent)
    render_plano(plan, a.saida, a.rascunho, a.sem_audio, a.prancha)

if __name__ == '__main__':
    main()

# Aliases do contrato (names usados no pedido de upgrade) — mesma assinatura essencial
render_canvas_bg = compor_fundo
render_floating_card = cartao_flutuante
render_ui_callout = ui_callout
apply_post_fx = aplicar_post
figma_selection_box = caixa_figma
def render_kinetic_text(spec, size, t, ini, dur=0.45):
    return texto_cinetico(spec, size, t, ini, dur)
def animate_counter(de, para, t, dur, fmt='{}'):
    return contador(de, para, t, dur, fmt)
