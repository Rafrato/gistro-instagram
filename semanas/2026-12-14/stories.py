# Stories da semana 2026-12-14 (todos automáticos, sem figurinha). python3 semanas/2026-12-14/stories.py
import sys; sys.path.insert(0, 'kit')
from stories_modelos import *
D = 'semanas/2026-12-14/'
S = lambda svg, nome: salvar_story(svg, D + 'story-' + nome + '.png')
# Segunda
S(mito_verdade(['"A 2ª parcela', 'do 13º é igual', 'à 1ª."'], 'Mito',
    ['O INSS e, quando houver, o IR saem', 'na 2ª parcela. Por isso ela costuma', 'ser menor que a 1ª.']), 'seg-0930')
S(post_novo(D + 'segunda-1.png', ['A 2ª parcela do 13º vence sexta.', 'Veja a conta no perfil.']), 'seg-1215')
S(dica('Dica de Natal', ['Separe o troco', 'antes do', 'movimento.'], 2,
    ['Notas pequenas e moedas acabam rápido', 'nos dias de pico. Separe na véspera.'], objeto('dinheiro', 300, 1080, 1.0)), 'seg-1830')
# Terça
S(dica('Dica de estoque', ['Reponha primeiro', 'o que mais vende', 'em dezembro.'], 2,
    ['Faltar o item mais procurado na semana', 'do Natal custa mais do que sobrar um pouco.'], objeto('caixa', 300, 1080, 1.0)), 'ter-0930')
S(reels_novo(D + 'reels-terca-quadro.png', ['Vendeu bem no Natal?', 'Cuidado com janeiro. Veja o Reels.']), 'ter-1230')
S(post_novo(D + 'terca.png', ['Checklist da semana do Natal.', 'Veja no perfil.']), 'ter-1515')
# Quarta
S(mito_verdade(['"Promoção de', 'janeiro é só para', 'quem vendeu mal."'], 'Mito',
    ['Promover o que sobrou das festas libera', 'espaço e transforma estoque parado', 'em dinheiro.']), 'qua-0930')
S(post_novo(D + 'quarta.png', ['Dezembro de quem tem loja.', 'Veja no perfil e marque alguém.']), 'qua-1215')
S(bastidores(['Na prévia, o fim', 'do mês vem com', 'o que conferir.'], 2, 'telas/integracoes-o-que-conferir.png',
    ['Antes de mandar o mês para o contador,', 'a lista mostra o que ainda falta ver.']), 'qua-1830')
# Quinta
S(post_novo(D + 'quinta.png', ['A mercadoria chegou e o boleto', 'já fica anotado. Veja no perfil.']), 'qui-0915')
S(dica('Lembrete', ['Amanhã vence', 'a 2ª parcela', 'do 13º.'], 2,
    ['Sexta, 18/12. O dia 20 cai num domingo,', 'então o pagamento antecipa.'], objeto('calendario', 300, 1080, 1.0)), 'qui-1230')
S(reels_novo(D + 'reels-quinta-quadro.png', ['Antes de fechar o caixa no Natal,', 'confira 3 números. Veja o Reels.']), 'qui-1730')
# Sexta
S(checklist('Hoje', ['Último dia da', '2ª parcela', 'do 13º.'], 1,
    ['Pagamento feito até hoje', 'INSS e IR, quando houver, descontados', 'Comprovante guardado', 'Recibo assinado pelo funcionário'],
    ['Na dúvida sobre os valores,', 'fale com o seu contador.']), 'sex-0930')
S(post_novo(D + 'sexta-1.png', ['5 tarefas entre o Natal e o', 'Ano-Novo. Veja no perfil.']), 'sex-1115')
S(resumo(['Resumo', 'da semana'], [(D + 'segunda-1.png', 'Seg · 2ª parcela do 13º'), (D + 'terca.png', 'Ter · Checklist do Natal'),
    (D + 'quinta.png', 'Qui · O boleto anotado'), (D + 'sexta-1.png', 'Sex · 5 tarefas de fim de ano')]), 'sex-1830')
print('ok')
