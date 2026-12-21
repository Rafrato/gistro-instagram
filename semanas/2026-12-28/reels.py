# Reel de 31/12: tour da visão geral (celular, prévia com dados de demonstração).
# Motor de texto: reels/reel_palavra.py. Por cima, a tela do celular entra e rola devagar.
# Uso: python3 semanas/2026-12-28/reels.py [folha]
import sys, subprocess
sys.path.insert(0, 'reels')
import reel_palavra as rp
from PIL import Image, ImageDraw

D = 'semanas/2026-12-28/'
CEL = Image.open(D + 'telas/celular-visao-geral-inteira.png').convert('RGB')
WX, WY, WW, WH = 150, 945, 780, 620            # janela da tela no vídeo
_cache = {}
def trecho(y0, y1):
    k = (y0, y1)
    if k not in _cache:
        im = CEL.crop((0, y0, CEL.width, y1)); s = WW / im.width
        _cache[k] = im.resize((WW, int(im.height * s)), Image.LANCZOS)
    return _cache[k]

MASK = Image.new('L', (WW, WH), 0); ImageDraw.Draw(MASK).rounded_rectangle((0, 0, WW - 1, WH - 1), radius=36, fill=255)

cenas = [
    dict(t0=0.0, t1=2.8, txt='Como o Gistro *abre o seu dia*', tam=120, ritmo=0.16, y=860),
    dict(t0=2.8, t1=8.0, txt='Quanto tem *hoje*', tam=100, ritmo=0.16, y=665, rotulo='1 de 3',
         apoio='e como fica com o que vence', tela=(720, 2310)),
    dict(t0=8.0, t1=13.6, txt='O que precisa *de você*', tam=100, ritmo=0.16, y=665, rotulo='2 de 3',
         apoio='contas vencidas e produtos acabando', tela=(3440, 5510)),
    dict(t0=13.6, t1=18.6, txt='O que *repor primeiro*', tam=100, ritmo=0.16, y=665, rotulo='3 de 3',
         apoio='com a quantidade para comprar', tela=(6140, 7190)),
]

def quadro(t):
    fr = rp.quadro(cenas, t)
    c = next((c for c in cenas if c['t0'] <= t < c['t1']), None)
    if c and c.get('tela'):
        lt = t - c['t0']; dur = c['t1'] - c['t0']
        im = trecho(*c['tela']); extra = max(0, im.height - WH)
        k_in = rp.ease((lt - 0.5) / 0.35)
        if k_in > 0:
            prog = rp.ease(max(0.0, (lt - 1.4) / (dur - 1.9)))
            y = int(extra * min(1.0, prog))
            win = Image.new('RGB', (WW, WH), (255, 255, 255))
            win.paste(im.crop((0, y, WW, min(im.height, y + WH))), (0, 0))
            oy = WY + int(60 * (1 - k_in))
            d = ImageDraw.Draw(fr)
            d.rounded_rectangle((WX - 4, oy - 4, WX + WW + 3, oy + WH + 3), radius=40, fill=rp.TINT)
            fr.paste(win, (WX, oy), MASK)
            f = rp.F('Inter-Medium.otf', 32); txt = 'Prévia do Gistro, com dados de demonstração.'
            tw = d.textlength(txt, font=f); d.text(((rp.W - tw) / 2, WY + WH + 34), txt, font=f, fill=rp.MUT)
    return fr

def render(saida):
    total = cenas[-1]['t1'] + rp.FIM
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{rp.W}x{rp.H}', '-r', str(rp.FPS), '-i', '-',
           '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(total * rp.FPS)):
        p.stdin.write(quadro(i / rp.FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if 'folha' in sys.argv:
        tempos = [0.3, 1.5, 3.6, 5.5, 7.8, 9.4, 11.5, 13.4, 15.0, 18.0, 19.5, 21.5]
        lw, lh = 270, 480
        s = Image.new('RGB', (4 * 290 + 20, 3 * 550 + 20), (245, 246, 243)); d = ImageDraw.Draw(s)
        for k, t in enumerate(tempos):
            q = quadro(t).resize((lw, lh)); x = 20 + (k % 4) * 290; y = 20 + (k // 4) * 550
            s.paste(q, (x, y)); d.text((x, y + lh + 12), f'{t:.1f} s', font=rp.F('Inter-SemiBold.otf', 30), fill=rp.INK)
        s.save(D + 'roteiro-reel.png')
        quadro(5.0).save(D + 'reel-capa.png')
    else:
        render(D + 'reel-visao-geral.mp4')
