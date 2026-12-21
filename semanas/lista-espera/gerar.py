# Post (carrossel) e stories chamando para a lista de espera. python3 semanas/lista-espera/gerar.py
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from carrossel import *
from stories_modelos import *
from stories_modelos import _fim, _rot
D = 'semanas/lista-espera/'
T = 4
# 1. Capa
s = rotulo('Novidade') + pagina(1, T)
s += titulo(84, 300, ['A lista de espera', 'do Gistro', 'está aberta.'], 112, destaque=2)
s += texto(84, 700, ['Teste antes de todo mundo.'], 48, INK, 600)
s += personagem('lucia', 'comemora', x=800, pe=1180, altura=470)
s += arraste(1040, 84) + assinatura()
salvar(post(s), D + 'post-1.png')
# 2. O que é
s = rotulo('O que é o Gistro') + pagina(2, T)
s += titulo(84, 280, ['Contas e estoque', 'da sua loja,', 'num lugar só.'], 92, destaque=2)
s += janela(84, 620, 912, 'telas/painel-atencao.png')
s += texto(84, 1100, ['O dia começa pelo que precisa de você.', 'Imagem da prévia, com dados de demonstração.'], 34, MUT, 500)
s += assinatura()
salvar(post(s), D + 'post-2.png')
# 3. Quem entra na lista
s = rotulo('Quem entra na lista') + pagina(3, T)
s += titulo(84, 300, ['O que você', 'ganha'], 104, destaque=1)
s += item(560, ['Convite para testar', 'antes do lançamento'])
s += item(720, ['Novidades do Gistro', 'em primeira mão'])
s += item(880, ['Sua opinião ajuda a decidir', 'o que vem primeiro'])
s += assinatura()
salvar(post(s), D + 'post-3.png')
# 4. Como entrar
s = rotulo('Como entrar') + pagina(4, T)
s += titulo(84, 300, ['Leva menos', 'de um minuto.'], 104, destaque=1)
for i, (n, t) in enumerate([('1', ['Toque no link da bio', 'do @seugistro']), ('2', ['Preencha nome, WhatsApp', 'e um pouco do seu negócio']), ('3', ['Pronto: avisamos você', 'pelo WhatsApp'])]):
    y = 560 + i * 170
    s += f'<rect x="84" y="{y}" width="110" height="110" rx="55" fill="{LIME}"/>'
    s += f'<text x="139" y="{y+76}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="700" font-size="60" fill="{INK}">{n}</text>'
    s += texto(230, y + 44, t, 40, INK, 600)
s += botao(84, 1080, 'Sem custo e sem compromisso', 640, 34)
s += assinatura()
salvar(post(s), D + 'post-4.png')

# Stories
salvar_story(_fim(_rot('Novidade') + titulo(84, 470, ['A lista de espera', 'do Gistro', 'está aberta.'], 92, destaque=2)
    + texto(84, 860, ['Teste antes de todo mundo, sem custo', 'e sem compromisso.'], 40, MUT)
    + botao(84, 1120, 'Link na bio do @seugistro', 700, 38)), D + 'story-1-anuncio.png')
salvar_story(post_novo(D + 'post-1.png', ['Como entrar na lista de espera.', 'Veja no perfil.']), D + 'story-2-post-novo.png')
salvar_story(_fim(_rot('Lista de espera') + titulo(84, 470, ['Quem entra', 'na lista'], 92, destaque=1)
    + item(740, ['Testa antes do', 'lançamento']) + item(900, ['Recebe as novidades', 'em primeira mão'])
    + item(1060, ['Ajuda a decidir o que', 'vem primeiro'])
    + botao(84, 1260, 'Link na bio do @seugistro', 700, 38)), D + 'story-3-vantagens.png')
print('ok')
