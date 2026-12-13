# Vagas livres da semana 2026-12-14 (feed): sábado 19/12 10:00 e domingo 20/12 17:00.
# python3 semanas/2026-12-14/gerar-fimdesemana.py  (a partir da raiz do repositório)
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from carrossel import rotulo, item
D = 'semanas/2026-12-14/'

# ---------- Sábado 10:00 · comunidade e datas: vale-presente de Natal (Mari) ----------
s = rotulo('Vale-presente de Natal', 150)
s += titulo(84, 270, ['O vale-presente', 'é pago hoje e', 'usado depois.'], 92, destaque=2)
s += texto(84, 580, ['Anote cada vale assim que vender:'], 34, INK, 600)
for i, l in enumerate([['Número do vale e o', 'valor ou o serviço'], ['Data da venda e', 'até quando vale'],
                       ['Quem comprou e', 'quem vai usar']]):
    s += item(625 + i * 150, l, 620)
s += texto(84, 1125, ['Escreva a validade no próprio vale.'], 32, MUT, 500)
s += personagem('mari', 'aponta', x=880, pe=1268, altura=500, espelhar=True)
s += assinatura()
salvar(post(s), D + 'sabado.png')

# ---------- Domingo 17:00 · planejamento: a semana do Natal, um passo por dia (Rafa) ----------
def dia(y, rot, txt, fundo=TINT):
    return (f'<rect x="84" y="{y}" width="660" height="92" rx="22" fill="{fundo}"/>'
            f'<rect x="104" y="{y+18}" width="118" height="56" rx="28" fill="#fff"/>'
            f'<text x="163" y="{y+56}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="28" fill="{INK}">{rot}</text>'
            f'<text x="246" y="{y+57}" font-family="Inter" font-weight="600" font-size="30" fill="{INK}">{txt}</text>')

d = rotulo('Planejamento da semana', 150)
d += titulo(84, 270, ['Semana do Natal:', 'um passo', 'por dia.'], 88, destaque=2)
passos = [('Seg 21', 'Último pedido ao fornecedor'), ('Ter 22', 'Pague antes o que vence dia 25'),
          ('Qua 23', 'Lembre quem ficou de pagar'), ('Qui 24', 'Confira o caixa antes de fechar'),
          ('Sex 25', 'Natal: descanse'), ('Sáb 26', 'Anote as trocas no estoque')]
for i, (r, t) in enumerate(passos):
    d += dia(530 + i * 106, r, t, LIME if r.startswith('Sex') else TINT)
d += personagem('rafa', 'pensa', x=900, pe=1268, altura=480, espelhar=True)
d += assinatura()
salvar(post(d), D + 'domingo.png')
print('ok')
