# Vagas livres da semana 2026-12-07 (feed): terça 15:00, sábado 10:00 e domingo 17:00.
# python3 semanas/2026-12-07/gerar-vagas.py  (a partir da raiz do repositório)
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from carrossel import rotulo, item
D = 'semanas/2026-12-07/'

# ---------- Terça 15:00 · gistro, problema e solução: Movimentações (Ana) ----------
t = titulo(84, 160, ['Sumiu da prateleira', 'e ninguém sabe', 'para onde foi?'], 80, destaque=2)
t += texto(84, 408, ['Troca, quebra, consumo: sem o motivo anotado,', 'o estoque não fecha.'], 30, MUT)
t += janela(84, 480, 912, 'telas/movimentacoes.png')
t += texto(84, 1050, ['Na prévia do Gistro, cada entrada e saída', 'fica registrada com o motivo e com', 'quanto ficou depois.'], 34, INK, 500)
t += personagem('ana', 'pensa', x=890, pe=1280, altura=290)
t += assinatura()
salvar(post(t), D + 'terca.png')

# ---------- Sábado 10:00 · comunidade e datas: encomendas de Natal (João) ----------
s = rotulo('Encomendas de Natal', 150)
s += titulo(84, 270, ['Pegou encomenda', 'de Natal? Anote', '4 coisas na hora.'], 92, destaque=2)
for i, l in enumerate([['Nome e telefone', 'de quem pediu'], ['O que, quanto', 'e de que jeito'],
                       ['Dia e hora da', 'retirada ou entrega'], ['Quanto já foi pago', 'e quanto falta']]):
    s += item(560 + i * 150, l, 640)
s += personagem('joao', 'caixa', x=880, pe=1268, altura=500, espelhar=True)
s += assinatura()
salvar(post(s), D + 'sabado.png')

# ---------- Domingo 17:00 · planejamento: a conta da semana (Bia) ----------
def linha(y, rot, valor, fundo):
    return (f'<rect x="84" y="{y}" width="640" height="116" rx="24" fill="{fundo}"/>'
            f'<text x="124" y="{y+72}" font-family="Inter" font-weight="600" font-size="36" fill="{INK}">{rot}</text>'
            f'<text x="690" y="{y+74}" text-anchor="end" font-family="Inter Display, Inter" font-weight="700" font-size="44" fill="{INK}">{valor}</text>')

d = rotulo('Planejamento da semana', 150)
d += titulo(84, 270, ['Antes de segunda,', 'faça a conta', 'da semana.'], 88, destaque=2)
d += linha(560, 'Vai entrar', 'R$ 3.200', TINT)
d += linha(696, 'Vai sair', 'R$ 2.700', TINT)
d += linha(832, 'Sobra prevista', 'R$ 500', LIME)
d += texto(84, 994, ['Exemplo ilustrativo'], 26, MUT, 600)
d += texto(84, 1080, ['Se a sobra der negativa, é melhor', 'descobrir hoje do que na sexta.'], 34, INK, 500)
d += personagem('bia', 'pensa', x=890, pe=1268, altura=500, espelhar=True)
d += assinatura()
salvar(post(d), D + 'domingo.png')
print('ok')
