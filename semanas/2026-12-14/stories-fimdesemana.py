# Stories das vagas livres da semana 2026-12-14: sábado 19/12 e domingo 20/12 (3 por dia).
# python3 semanas/2026-12-14/stories-fimdesemana.py  (a partir da raiz do repositório)
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from stories_modelos import dica, post_novo, _rot, _fim
D = 'semanas/2026-12-14/'
S = lambda svg, nome: salvar_story(svg, D + 'story-' + nome + '.png')

# ---------- Sábado 19/12 ----------
# 09:30 · independente (agendado direto): plano B para a maquininha, com a Ana
S(dica('Antes de abrir', ['A maquininha', 'também precisa', 'de plano B.'], 2,
       ['Bateria carregada, bobina de reserva', 'e um jeito combinado de receber', 'se a internet cair.'],
       personagem('ana', 'aponta', x=860, pe=1575, altura=460, espelhar=True)), 'sabado-0930')

# 10:15 · post novo (rascunho)
S(post_novo(D + 'sabado.png', ['Vale-presente: pago hoje, usado', 'depois. Veja no perfil.']), 'sabado-1015')

# 18:00 · independente (agendado direto): mito ou verdade, com o João
m = _rot('Mito ou verdade?') + titulo(84, 470, ['"Loja cheia', 'é sinal de', 'lucro alto."'], 84)
y = 470 + 3 * 94 + 60
m += (f'<rect x="84" y="{y}" width="360" height="110" rx="55" fill="{LIME}"/>'
      f'<text x="264" y="{y+74}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="700" font-size="60" fill="{INK}">Mito</text>')
m += texto(84, y + 200, ['Desconto, parcela e taxa do cartão', 'levam parte da venda. Confira quanto', 'sobra, não só quanto vendeu.'], 40, INK, 500)
m += personagem('joao', 'aponta', x=860, pe=1575, altura=400, espelhar=True)
S(_fim(m), 'sabado-1800')

# ---------- Domingo 20/12 ----------
# 10:00 · independente (agendado direto): quanto custou o Natal da loja, com o Carlos
S(dica('Dica de fim de ano', ['Quanto custou', 'o Natal do seu', 'negócio?'], 2,
       ['Decoração, embalagem, hora extra,', 'brinde: anote esses gastos à parte e', 'compare com o que o Natal vendeu.'],
       personagem('carlos', 'pensa', x=860, pe=1575, altura=440, espelhar=True)), 'domingo-1000')

# 17:15 · post novo (rascunho)
S(post_novo(D + 'domingo.png', ['Semana do Natal: um passo por dia.', 'Veja no perfil.']), 'domingo-1715')

# 19:00 · interativo (rascunho; figurinha de enquete colada no app), com a Bia
e = _rot('Enquete de domingo') + titulo(84, 470, ['No dia 24,', 'o seu negócio', 'abre?'], 100, destaque=2)
e += area_figurinha(84, 806, 760, 280, 'Enquete aqui')
e += texto(84, 1190, ['Vote e, se quiser, responda este', 'story com o seu horário.'], 38, INK, 500)
e += personagem('bia', 'celular', x=890, pe=1575, altura=420)
S(_fim(e), 'domingo-1900')
print('ok')
