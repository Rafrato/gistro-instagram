# Stories das vagas livres da semana 2026-12-07: sábado 12/12 e domingo 13/12 (3 por dia).
# python3 semanas/2026-12-07/stories-vagas.py  (a partir da raiz do repositório)
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from stories_modelos import dica, post_novo, _rot, _fim
D = 'semanas/2026-12-07/'
S = lambda svg, nome: salvar_story(svg, D + 'story-' + nome + '.png')

# ---------- Sábado 12/12 ----------
# 09:30 · independente (agendado direto): Pix na tela não é Pix na conta
S(dica('Antes de entregar', ['Pix na tela', 'do cliente não é', 'Pix na conta.'], 2,
       ['O comprovante pode ser falso ou de um', 'Pix só agendado. Confira no app do banco', 'antes de liberar a mercadoria.'],
       objeto('celular', 300, 1000, 1.2)), 'sabado-0930')

# 10:15 · post novo (rascunho)
S(post_novo(D + 'sabado.png', ['Encomenda de Natal: 4 coisas para', 'anotar na hora. Veja no perfil.']), 'sabado-1015')

# 18:00 · independente (agendado direto): mito ou verdade, com o Carlos
m = _rot('Mito ou verdade?') + titulo(84, 470, ['"Venda pequena', 'não precisa', 'ser anotada."'], 84)
y = 470 + 3 * 94 + 60
m += (f'<rect x="84" y="{y}" width="360" height="110" rx="55" fill="{LIME}"/>'
      f'<text x="264" y="{y+74}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="700" font-size="60" fill="{INK}">Mito</text>')
m += texto(84, y + 200, ['São as pequenas que mais escapam:', 'um pão, um café, uma bala. Somadas', 'no fim do mês, fazem diferença.'], 40, INK, 500)
m += personagem('carlos', 'aponta', x=860, pe=1575, altura=400, espelhar=True)
S(_fim(m), 'sabado-1800')

# ---------- Domingo 13/12 ----------
# 10:00 · independente (agendado direto): frase de domingo, com a Mari
S(dica('Frase de domingo', ['Descansar', 'também faz parte', 'do trabalho.'], 2,
       ['Quem toca o negócio precisa chegar', 'inteiro na segunda. Bom domingo.'],
       personagem('mari', 'comemora', x=820, pe=1575, altura=520)), 'domingo-1000')

# 17:15 · post novo (rascunho)
S(post_novo(D + 'domingo.png', ['A conta da semana em 3 linhas.', 'Veja no perfil.']), 'domingo-1715')

# 19:00 · interativo (rascunho; figurinha de enquete colada no app), com o Rafa
e = _rot('Enquete de domingo') + titulo(84, 470, ['Em dezembro,', 'o que mais', 'aperta o caixa?'], 100, destaque=2)
e += area_figurinha(84, 806, 760, 280, 'Enquete aqui')
e += texto(84, 1190, ['Vote e, se quiser, responda este', 'story contando o porquê.'], 38, INK, 500)
e += personagem('rafa', 'celular', x=890, pe=1575, altura=420)
S(_fim(e), 'domingo-1900')
print('ok')
