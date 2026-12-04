# Stories que substituem as enquetes (a figurinha dependia de publicação manual).
# python3 semanas/troca-enquetes/gerar.py
import sys; sys.path.insert(0, 'kit')
from stories_modelos import *
D = 'semanas/troca-enquetes/'
salvar_story(dica('Dica de compra', ['Antes do pedido,', 'veja o que vendeu', 'no último dezembro.'], 2,
    ['A venda do ano passado é o melhor ponto', 'de partida para não comprar demais.'], objeto('caixa', 300, 1080, 1.0)), D + 'story-0412.png')
salvar_story(dica('Contas a receber', ['Anote a data', 'em que cada venda', 'a prazo vence.'], 2,
    ['Sem a data, a cobrança depende', 'da memória, e o valor fica esquecido.'], objeto('calendario', 300, 1080, 1.0)), D + 'story-0712.png')
salvar_story(mito_verdade(['"Fechar o caixa', 'todo dia toma', 'muito tempo."'], 'Mito',
    ['Com as vendas e as retiradas anotadas', 'ao longo do dia, a conferência', 'leva poucos minutos.']), D + 'story-0912.png')
salvar_story(dica('Lembrete', ['Liste agora', 'os boletos', 'de janeiro.'], 2,
    ['As compras parceladas para o Natal', 'começam a vencer no início do ano.'], objeto('recibo', 300, 1080, 1.0)), D + 'story-1112.png')
print('ok')
