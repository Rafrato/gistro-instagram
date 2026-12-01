# Fim de semana 05-06/12/2026 (feed + stories). python3 semanas/2026-11-30/fimdesemana.py
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from carrossel import rotulo, item
from stories_modelos import dica, post_novo, mito_verdade, _rot, _fim
D = 'semanas/2026-11-30/'

# ---------- Sábado 10:00 · comunidade: troca de presente de Natal (Dona Lúcia) ----------
s = rotulo('Troca de presente', 150)
s += titulo(84, 270, ['Troca de Natal:', 'combine a regra', 'antes da venda.'], 92, destaque=2)
s += texto(84, 540, ['Na loja física, trocar produto sem defeito', 'não é obrigação. Mas o que a loja promete', 'precisa ser cumprido.'], 34, INK, 500)
for i, l in enumerate([['O prazo para', 'pedir a troca'], ['Onde fica escrito:', 'nota, etiqueta ou cartaz'], ['Se vale para peça', 'em promoção']]):
    s += item(680 + i * 150, l, 640)
s += texto(84, 1166, ['Na dúvida, consulte o Procon do seu estado.'], 28, MUT)
s += personagem('lucia', 'aponta', x=880, pe=1268, altura=500, espelhar=True)
s += assinatura()
salvar(post(s), D + 'sabado.png')

# ---------- Domingo 17:00 · planejamento: 4 perguntas antes de segunda (Carlos) ----------
d = rotulo('Domingo, 10 minutos', 150)
d += titulo(84, 270, ['A semana fica', 'mais leve quando', 'começa hoje.'], 88, destaque=2)
d += texto(84, 530, ['4 perguntas antes de abrir na segunda:'], 34, INK, 600)
for i, l in enumerate([['Quais contas', 'vencem até sexta?'], ['Quem precisa', 'pagar você?'], ['O que está acabando', 'na prateleira?'], ['Qual pedido', 'precisa sair já?']]):
    d += item(580 + i * 150, l, 620)
d += personagem('carlos', 'pensa', x=880, pe=1268, altura=520, espelhar=True)
d += assinatura()
salvar(post(d), D + 'domingo.png')

S = lambda svg, nome: salvar_story(svg, D + 'story-' + nome + '.png')
# Sábado
S(dica('Dica de dezembro', ['Embalagem de', 'presente também', 'é custo.'], 2,
    ['Papel, fita e sacola saem do seu caixa.', 'Inclua esse gasto no preço ou cobre à parte.'], objeto('etiqueta', 200, 940, 1.5)), 'sabado-0930')
S(post_novo(D + 'sabado.png', ['Troca de Natal: combine a regra', 'antes da venda. Veja no perfil.']), 'sabado-1015')
S(mito_verdade(['"Vendeu no cartão,', 'o dinheiro já', 'está na conta."'], 'Mito',
    ['No crédito, o valor costuma cair depois,', 'no prazo combinado com a maquininha.', 'Confira o seu antes de contar com ele.']), 'sabado-1800')
# Domingo
S(dica('Dica de organização', ['Um lugar só', 'para os', 'comprovantes.'], 2,
    ['Nota, boleto pago e recibo da semana', 'juntos facilitam o fechamento do mês.'], objeto('recibo', 240, 960, 1.3)), 'domingo-1000')
S(post_novo(D + 'domingo.png', ['4 perguntas para começar', 'a semana. Veja no perfil.']), 'domingo-1715')
e = _rot('Pergunta rápida') + titulo(84, 470, ['Você organiza', 'a semana no', 'domingo?'], 100, destaque=2)
e += area_figurinha(84, 806, 760, 280, 'Enquete: Sempre / Vou no improviso')
e += texto(84, 1190, ['Conta para a gente: o domingo', 'é de descanso ou de planejamento?'], 38, INK, 500)
e += personagem('mari', 'celular', x=870, pe=1575, altura=430)
S(_fim(e), 'domingo-1900')
print('ok')
