# Stories da semana 2026-12-21 (3 por dia, segunda 21 a domingo 27/12).
# python3 semanas/2026-12-21/stories.py  (a partir da raiz do repositório)
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from stories_modelos import dica, post_novo, reels_novo, checklist, _rot, _fim
D = 'semanas/2026-12-21/'
S = lambda svg, nome: salvar_story(svg, D + 'story-' + nome + '.png')
P = lambda nome, pose, x=860, alt=500, esp=False: personagem(nome, pose, x=x, pe=1575, altura=alt, espelhar=esp)

def interativo(rot, linhas, rotulo_fig, apoio, pers, dest=None, h=280):
    e = _rot(rot) + titulo(84, 470, linhas, 100, destaque=len(linhas) - 1 if dest is None else dest)
    y = 470 + len(linhas) * 112
    e += area_figurinha(84, y, 760, h, rotulo_fig) + texto(84, y + h + 100, apoio, 38, INK, 500) + pers
    return _fim(e)

def caixas(rot, linhas, itens, pers, larg=600, rodape=()):
    """Mini checklist com personagem ao lado."""
    s = _rot(rot) + titulo(84, 470, linhas, 92, destaque=len(linhas) - 1)
    y = 470 + len(linhas) * 103 + 20
    for i, it in enumerate(itens):
        yy = y + i * 138
        s += (f'<rect x="84" y="{yy}" width="{larg}" height="114" rx="22" fill="{TINT}"/>'
              f'<rect x="112" y="{yy+31}" width="52" height="52" rx="13" fill="#fff" stroke="{INK}" stroke-width="4"/>')
        s += texto(192, yy + 69, [it], 35, INK, 600)
    s += texto(84, y + len(itens) * 138 + 46, list(rodape), 36, MUT)
    return _fim(s + pers)

# ---------- Segunda 21/12 ----------
S(caixas('Semana do Natal', ['O horário de', 'Natal já está', 'avisado?'],
         ['Na porta da loja', 'No perfil do Instagram', 'Nos mapas do celular', 'Para os clientes fiéis'],
         P('rafa', 'aponta', 870, 540, True)), 'segunda-0930')
S(post_novo(D + 'segunda.png', ['O banco fecha antes da sua loja.', 'Veja no perfil.']), 'segunda-1215')
S(interativo('Enquete de segunda', ['Hoje, o que mais', 'entra no', 'seu caixa?'], 'Enquete aqui',
             ['Vote e, se quiser, conte', 'como era no ano passado.'], P('bia', 'celular', 880, 440)), 'segunda-1800')

# ---------- Terça 22/12 ----------
S(dica('Dica de prateleira', ['Chegou produto', 'novo? O antigo', 'vai para a frente.'], 2,
       ['Assim, o que vence antes também', 'sai antes, e menos coisa se perde.'], P('ana', 'caixa', 840, 560)), 'terca-0930')
S(reels_novo(D + 'reels-terca-quadro.png', ['Depois do Natal, não reponha tudo.', 'Veja no perfil.']), 'terca-1215')
S(post_novo(D + 'terca.png', ['O que repor primeiro quando a', 'prateleira esvazia? Veja no perfil.']), 'terca-1515')

# ---------- Quarta 23/12 ----------
S(dica('Dica para quem presta serviço', ['Orçamento sem', 'data vira preço', 'antigo.'], 2,
       ['Escreva até quando o valor vale.', 'Peça e material mudam de preço.'], P('carlos', 'aponta', 860, 560, True)), 'quarta-0930')
S(post_novo(D + 'quarta-1.png', ['MEI: o teto muda em janeiro,', 'a conta é de agora. Veja no perfil.']), 'quarta-1215')
S(interativo('Enquete para MEI', ['Você já sabe', 'quanto faturou', 'em 2026?'], 'Enquete aqui',
             ['Responda sem medo:', 'ainda dá tempo de somar.'], P('mari', 'pensa', 880, 440, True)), 'quarta-1800')

# ---------- Quinta 24/12 ----------
S(post_novo(D + 'quinta.png', ['O aluguel volta todo mês. Anotar,', 'só uma vez. Veja no perfil.']), 'quinta-0915')
S(dica('Véspera de Natal', ['Não deixe a', 'gaveta cheia', 'no feriado.'], 2,
       ['Antes de fechar, conte o dinheiro,', 'anote o total e guarde tudo em um', 'lugar seguro.'], P('ana', 'aponta', 860, 520, True)), 'quinta-0930')
S(reels_novo(D + 'reels-quinta-quadro.png', ['Quanto o seu negócio te pagou', 'em 2026? Veja no perfil.']), 'quinta-1715')

# ---------- Sexta 25/12 ----------
n = _rot('25 de dezembro') + titulo(84, 480, ['Feliz Natal', 'para quem fez', 'o ano acontecer.'], 112, destaque=0)
n += texto(84, 850, ['No balcão, na oficina, no salão', 'ou na rua. Bom descanso.'], 42, INK, 500)
n += ''.join(personagem(a, b, x=x, pe=1550, altura=540) for a, b, x in [('ana', 'comemora', 270), ('carlos', 'normal', 540), ('mari', 'comemora', 810)])
S(_fim(n), 'sexta-0930')
S(post_novo(D + 'sexta.png', ['Qual venda marcou o seu ano?', 'Veja no perfil.']), 'sexta-1115')
S(dica('Vai abrir amanhã?', ['Separe um canto', 'só para', 'as trocas.'], 2,
       ['Misturado à prateleira, o que voltou', 'pode ser vendido de novo sem', 'ninguém conferir.'], P('lucia', 'aponta', 860, 520, True)), 'sexta-1800')

# ---------- Sábado 26/12 ----------
S(caixas('Antes de guardar a decoração', ['Anote agora', 'para o Natal', 'de 2027.'],
         ['O que sobrou', 'O que faltou', 'Quanto gastou', 'Em que caixa está'],
         P('mari', 'caixa', 870, 540)), 'sabado-0930')
S(post_novo(D + 'sabado.png', ['Toda troca mexe no estoque', 'duas vezes. Veja no perfil.']), 'sabado-1015')
S(dica('Bastidores da prévia', ['Esqueceu o nome', 'do produto?'], 1,
       ['Na prévia do Gistro, a busca de produtos', 'também aceita marca, SKU ou código', 'de barras. Ainda está em construção.'],
       objeto('etiqueta', 110, 1030, 1.0) + P('rafa', 'pensa', 840, 540, True)), 'sabado-1800')

# ---------- Domingo 27/12 ----------
m = _rot('Mito ou verdade?') + titulo(84, 470, ['"Virou o ano,', 'posso jogar os', 'papéis fora."'], 92)
m += (f'<rect x="84" y="800" width="360" height="110" rx="55" fill="{LIME}"/>'
      f'<text x="264" y="874" text-anchor="middle" font-family="Inter Display, Inter" font-weight="700" font-size="60" fill="{INK}">Mito</text>')
m += texto(84, 1000, ['Notas e comprovantes de 2026 ainda', 'servem para a declaração anual', 'e para tirar dúvidas do contador.'], 40, INK, 500)
S(_fim(m + P('joao', 'aponta', 860, 400, True)), 'domingo-1000')
S(post_novo(D + 'domingo.png', ['A foto do seu negócio em 31/12:', '4 números. Veja no perfil.']), 'domingo-1715')
S(interativo('Pergunta de domingo', ['O que você quer', 'fazer diferente', 'em 2027?'], 'Caixa de perguntas aqui',
             ['Pode ser uma coisa só.', 'Escreva do seu jeito.'], P('carlos', 'celular', 880, 440)), 'domingo-1900')
print('ok')
