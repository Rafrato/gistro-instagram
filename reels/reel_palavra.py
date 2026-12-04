"""Reels do Gistro com legenda palavra por palavra (1080x1920, 30 fps). Segue reels/ESTILO.md.

Cada cena: dict(t0, t1, txt, tam=128, ritmo=0.2, inicio=0.0, rotulo=None, obj=None, apoio=None)
- txt: palavras separadas por espaço; *trecho* recebe o marca-texto verde.
- As palavras entram uma a uma (ritmo = segundos entre palavras) com um "pop" curto.
- obj: nome de um objeto do kit (kit/objetos.py); entra com pulo e flutua de leve.
- apoio: frase menor que entra depois da última palavra.
Uso: render(cenas, saida) · quadro(cenas, t).save(...) · folha(cenas, [t...], saida) para o roteiro em quadros.
"""
import math, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
INK = (17, 40, 0); LIME = (159, 232, 112); MUT = (89, 99, 79); BG = (255, 255, 255); TINT = (238, 244, 233)
FD = '/usr/share/fonts/opentype/inter/'
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIM = 3.5                                   # duração do encerramento
_f = {}
def F(n, s):
    k = (n, int(s))
    if k not in _f: _f[k] = ImageFont.truetype(FD + n, int(s))
    return _f[k]
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def back(t):                                # passa um pouco do ponto e volta (pulo)
    t = max(0.0, min(1.0, t)); c = 1.70158; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

_png = {}
def _svg_png(svg, w, h, chave):
    if chave not in _png:
        tmp = tempfile.mkdtemp(); s = os.path.join(tmp, 'a.svg'); p = os.path.join(tmp, 'a.png')
        open(s, 'w').write(svg)
        subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(h), s, '-o', p], check=True)
        _png[chave] = Image.open(p).convert('RGBA')
    return _png[chave]

def objeto_png(nome, lado=420):
    sys.path.insert(0, os.path.join(RAIZ, 'kit')); from objetos import ob
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400">{ob(nome)}</svg>'
    return _svg_png(svg, lado, lado, ('ob', nome, lado))

def palavra_png():
    svg = open(os.path.join(RAIZ, 'marca', 'palavra.svg')).read()
    tmp = tempfile.mkdtemp(); s = os.path.join(tmp, 'p.svg'); p = os.path.join(tmp, 'p.png')
    if 'palavra' not in _png:
        open(s, 'w').write(svg); subprocess.run(['rsvg-convert', '-w', '640', s, '-o', p], check=True)
        _png['palavra'] = Image.open(p).convert('RGBA')
    return _png['palavra']

def _tokens(txt):
    out, dest = [], False
    for w in txt.split():
        ini = w.startswith('*'); fim = '*' in (w[1:] if ini else w)
        limpo = w.replace('*', '')
        out.append((limpo, dest or ini))
        if ini: dest = True
        if fim: dest = False
    return out

def _layout(d, cena):
    tam = cena.get('tam', 128); f = F('InterDisplay-Bold.otf', tam); esp = d.textlength(' ', font=f)
    linhas, atual, larg = [], [], 0
    for i, (w, dest) in enumerate(_tokens(cena['txt'])):
        lw = d.textlength(w, font=f)
        if atual and larg + esp + lw > 920:
            linhas.append((atual, larg)); atual, larg = [], 0
        atual.append((i, w, dest, lw)); larg += (esp if larg else 0) + lw
    linhas.append((atual, larg))
    alt = tam * 1.18; topo = cena.get('y', 900) - alt * len(linhas) / 2
    pos = []
    for li, (ws, lg) in enumerate(linhas):
        x = (W - lg) / 2; y = topo + li * alt
        for (i, w, dest, lw) in ws:
            pos.append(dict(i=i, w=w, dest=dest, x=x, y=y, lw=lw)); x += lw + esp
    return pos, f, tam, topo + alt * len(linhas)

def _cena(fr, d, c, lt, total_t, t):
    ritmo = c.get('ritmo', 0.2); ini = c.get('inicio', 0.0)
    pos, f, tam, base = _layout(d, c)
    if c.get('rotulo'):
        fr_ = F('Inter-Bold.otf', 40); tw = d.textlength(c['rotulo'], font=fr_)
        x = (W - tw) / 2
        d.rounded_rectangle((x - 30, 440, x + tw + 30, 516), radius=38, fill=TINT)
        d.text((x, 452), c['rotulo'], font=fr_, fill=INK)
    run = None                                           # marca-texto: um bloco contínuo por trecho na mesma linha
    def _fecha(r):
        if r: d.rounded_rectangle((r[0], r[1] + tam * 0.10, r[2], r[1] + tam * 1.10), radius=16, fill=LIME)
    for p in pos:
        k = ease((lt - ini - p['i'] * ritmo) / 0.16) if p['i'] or ini else 1.0
        if p['dest'] and k > 0:
            dir_ = p['x'] + (p['lw'] + 14) * k
            if run and run[1] == p['y']: run[2] = dir_
            else: _fecha(run); run = [p['x'] - 14, p['y'], dir_]
        else:
            _fecha(run); run = None
    _fecha(run)
    for p in pos:
        dt = lt - ini - p['i'] * ritmo
        if dt < 0: continue
        k = ease(dt / 0.18); s = 1 + 0.22 * (1 - k)
        if abs(s - 1) < 0.01:
            d.text((p['x'], p['y']), p['w'], font=f, fill=INK)
        else:
            fs = F('InterDisplay-Bold.otf', tam * s); lw = d.textlength(p['w'], font=fs)
            d.text((p['x'] + p['lw'] / 2 - lw / 2, p['y'] - tam * (s - 1) / 2), p['w'], font=fs, fill=INK)
    n = len(pos); fim_pal = ini + (n - 1) * ritmo
    if c.get('apoio'):
        k = ease((lt - fim_pal - 0.35) / 0.25)
        if k > 0:
            fa = F('Inter-SemiBold.otf', 50); y = base + 40 + 20 * (1 - k)
            for ln in c['apoio'] if isinstance(c['apoio'], list) else [c['apoio']]:
                tw = d.textlength(ln, font=fa)
                d.text(((W - tw) / 2, y), ln, font=fa, fill=MUT + (int(255 * k),)); y += 70
            base = y
    if c.get('obj'):
        k = back((lt - c.get('obj_t', fim_pal + 0.2)) / 0.45)
        if k > 0.05:
            lado = c.get('obj_lado', 440); im = objeto_png(c['obj'], lado)
            s = max(k, 0.2)
            im2 = im.resize((max(1, int(lado * s)), max(1, int(lado * s))))
            flut = 10 * math.sin(lt * 2.4)
            cx = W / 2; cy = c.get('obj_y', max(base + 60 + lado / 2, 1240)) + flut
            fr.paste(im2, (int(cx - im2.width / 2), int(cy - im2.height / 2)), im2)
    # barra de progresso no topo
    prog = min(1.0, t / total_t)
    d.rounded_rectangle((84, 300, W - 84, 312), radius=6, fill=TINT)
    d.rounded_rectangle((84, 300, 84 + (W - 168) * prog, 312), radius=6, fill=LIME)

def _fim(fr, d, t):
    pal = palavra_png(); k = ease(t / 0.4)
    m = pal.copy(); m.putalpha(m.getchannel('A').point(lambda v: int(v * k)))
    fr.paste(m, ((W - pal.width) // 2, int(660 + 40 * (1 - k))), m)
    k2 = ease((t - 0.5) / 0.3)
    if k2 > 0:
        f = F('InterDisplay-Bold.otf', 72); txt = 'Em construção'; tw = d.textlength(txt, font=f); x = (W - tw) / 2; y = 1000 + 20 * (1 - k2)
        d.rounded_rectangle((x - 30, y - 6, x + tw + 30, y + 96), radius=18, fill=LIME)
        d.text((x, y + 4), txt, font=f, fill=INK)
    k3 = ease((t - 1.2) / 0.3)
    if k3 > 0:
        f = F('InterDisplay-Bold.otf', 64); txt = 'Siga @seugistro'; tw = d.textlength(txt, font=f); x = (W - tw) / 2; y = 1160
        d.rounded_rectangle((x - 40, y - 14, x + tw + 40, y + f.size + 26), radius=60, fill=INK)
        d.text((x, y), txt, font=f, fill=(255, 255, 255))

def quadro(cenas, t):
    fr = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(fr, 'RGBA')
    fim_t0 = cenas[-1]['t1']
    if t >= fim_t0:
        _fim(fr, d, t - fim_t0); return fr
    c = next(c for c in cenas if c['t0'] <= t < c['t1'])
    _cena(fr, d, c, t - c['t0'], fim_t0, t)
    return fr

def render(cenas, saida):
    total = cenas[-1]['t1'] + FIM
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(quadro(cenas, i / FPS).tobytes())
    p.stdin.close(); p.wait()

def folha(cenas, tempos, saida, colunas=4, legenda=True):
    """Roteiro em quadros: um quadro por instante, em grade, com o tempo embaixo."""
    lw, lh = 270, 480; linhas = math.ceil(len(tempos) / colunas)
    s = Image.new('RGB', (colunas * (lw + 20) + 20, linhas * (lh + 70) + 20), (245, 246, 243)); d = ImageDraw.Draw(s)
    for k, t in enumerate(tempos):
        q = quadro(cenas, t).resize((lw, lh)); x = 20 + (k % colunas) * (lw + 20); y = 20 + (k // colunas) * (lh + 70)
        s.paste(q, (x, y)); d.rectangle((x, y, x + lw - 1, y + lh - 1), outline=(220, 222, 216))
        if legenda: d.text((x, y + lh + 12), f'{t:.1f} s', font=F('Inter-SemiBold.otf', 30), fill=INK)
    s.save(saida)
