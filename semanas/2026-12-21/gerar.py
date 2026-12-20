# Artes do feed da semana 2026-12-21 (segunda 21 a domingo 27/12).
# python3 semanas/2026-12-21/gerar.py  (a partir da raiz do repositório)
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from carrossel import *
from PIL import Image
D = 'semanas/2026-12-21/'

def linha(y, rot, txt, larg=660, fundo=TINT, wr=130, tam=30):
    """Faixa com uma etiqueta (data) e um texto."""
    return (f'<rect x="84" y="{y}" width="{larg}" height="96" rx="22" fill="{fundo}"/>'
            f'<rect x="104" y="{y+20}" width="{wr}" height="56" rx="28" fill="#fff"/>'
            f'<text x="{104+wr/2}" y="{y+58}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="28" fill="{INK}">{rot}</text>'
            f'<text x="{104+wr+24}" y="{y+59}" font-family="Inter" font-weight="600" font-size="{tam}" fill="{INK}">{txt}</text>')

# ---------- Segunda 12:00 · educativo: bancos no fim de ano (Ana) ----------
s = rotulo('Fim de ano')
s += titulo(84, 270, ['O banco fecha', 'antes da', 'sua loja.'], 96, destaque=2)
for i, (r, t) in enumerate([('Qui 24/12', 'Agências das 9h às 11h*'), ('Sex 25/12', 'Natal: fechado'),
                            ('Qua 30/12', 'Último dia normal do ano'), ('Qui 31/12', 'Sem atendimento na agência'),
                            ('Seg 4/1', 'As agências reabrem')]):
    s += linha(550 + i * 110, r, t, 690, LIME if i == 2 else TINT, 180)
s += texto(84, 1146, ['*Horário de Brasília. O Pix funciona todos os dias.', 'Fonte: Febraban.'], 26, MUT, 500)
s += personagem('ana', 'pensa', x=910, pe=1268, altura=490, espelhar=True)
s += assinatura()
salvar(post(s), D + 'segunda.png')

# ---------- Terça 15:00 · problema e solução: lista de compras (João) ----------
crop = Image.open('telas/lista-de-compras.png').crop((0, 196, 1308, 566)); crop.save(D + 'tela-lista-de-compras.png')
t = rotulo('Na prévia do Gistro')
t += titulo(84, 270, ['O Natal esvazia', 'a prateleira. O que', 'repor primeiro?'], 92, destaque=2)
t += janela(84, 540, 912, D + 'tela-lista-de-compras.png')
h = 912 * crop.size[1] / crop.size[0]; k = 912 / 1308
t += marcar(84 + 1165 * k, 540 + 44 + 84 * k, 138 * k, 268 * k).replace(f'rx="{268*k/2}"', 'rx="22"')
t += texto(84, 540 + 44 + h + 100, ['A lista de compras mostra quanto', 'falta para cada produto voltar ao', 'mínimo. Menos chute na reposição.'], 35, INK, 500)
t += personagem('joao', 'pensa', x=900, pe=1268, altura=400)
t += assinatura()
salvar(post(t), D + 'terca.png')

# ---------- Quarta 12:00 · carrossel: teto do MEI (6 imagens, Mari na capa) ----------
T = 6
c = rotulo('MEI') + pagina(1, T)
c += titulo(84, 300, ['MEI: quanto', 'você faturou', 'em 2026?'], 124, destaque=2)
c += texto(84, 730, ['O teto muda em janeiro.', 'A conta é de agora.'], 48, INK, 600)
c += personagem('mari', 'pensa', x=850, pe=1268, altura=600, espelhar=True) + arraste(1040, 84) + assinatura()
salvar(post(c), D + 'quarta-1.png')

c = rotulo('O limite') + pagina(2, T)
c += titulo(84, 300, ['O teto novo só', 'vale em 2027.'], 104, destaque=1)
for i, (a, v, f) in enumerate([('Em 2026', 'R$ 81 mil', TINT), ('A partir de 1º/1/2027', 'R$ 110 mil', LIME)]):
    y = 520 + i * 250
    c += f'<rect x="84" y="{y}" width="912" height="220" rx="28" fill="{f}"/>'
    c += texto(128, y + 70, [a], 36, INK, 600) + grande(124, y + 172, v, 100)
c += texto(84, 1090, ['O faturamento deste ano ainda se', 'compara com o limite antigo.'], 38, INK, 500) + assinatura()
salvar(post(c), D + 'quarta-2.png')

c = rotulo('A conta') + pagina(3, T)
c += titulo(84, 300, ['Some tudo o que', 'o negócio vendeu.'], 100, destaque=1)
for i, l in enumerate([['De janeiro a dezembro,', 'mês a mês'], ['Dinheiro, Pix, cartão:', 'tudo entra na soma'],
                       ['É o total vendido, antes de', 'descontar os gastos']]):
    c += item(510 + i * 155, l)
c += texto(84, 1040, ['Abriu em 2026? O limite é proporcional:', 'R$ 6.750 por mês, contando o mês', 'da abertura inteiro.'], 36, INK, 500) + assinatura()
salvar(post(c), D + 'quarta-3.png')

c = rotulo('E se passou?') + pagina(4, T)
c += titulo(84, 300, ['O que acontece', 'em 2027'], 104, destaque=1)
for i, (a, l) in enumerate([('Até R$ 81 mil', ['Continua MEI.']),
        ('Até R$ 97,2 mil', ['Continua MEI automaticamente, se', 'cumprir os demais requisitos.']),
        ('Até R$ 110 mil', ['Pode pedir nova opção pelo Simei', 'até 29 de janeiro.'])]):
    y = [490, 660, 870][i]; hh = [146, 186, 186][i]
    c += f'<rect x="84" y="{y}" width="912" height="{hh}" rx="26" fill="{TINT}"/>'
    c += f'<text x="124" y="{y+62}" font-family="Inter Display, Inter" font-weight="700" font-size="46" fill="{INK}">{a}</text>'
    c += texto(124, y + 112, l, 33, INK, 500)
c += texto(84, 1126, ['Acima disso, ou se abriu em 2026,', 'fale com um contador.'], 34, MUT, 500) + assinatura()
salvar(post(c), D + 'quarta-4.png')

c = rotulo('Para anotar') + pagina(5, T)
c += titulo(84, 300, ['3 datas do MEI', 'em 2027'], 104, destaque=1)
for i, (d, l) in enumerate([('20/1', ['DAS de dezembro', 'vence']), ('29/1', ['Prazo para pedir a', 'opção pelo Simei']),
                            ('31/5', ['Declaração anual com', 'o faturamento de 2026'])]):
    y = 510 + i * 200
    c += f'<rect x="84" y="{y}" width="912" height="172" rx="28" fill="{TINT}"/>'
    c += f'<rect x="112" y="{y+31}" width="236" height="110" rx="55" fill="{LIME}"/>'
    c += f'<text x="230" y="{y+107}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="700" font-size="60" fill="{INK}">{d}</text>'
    c += texto(388, y + 76, l, 38, INK, 600)
c += assinatura()
salvar(post(c), D + 'quarta-5.png')

c = rotulo('Resumo') + pagina(6, T)
c += titulo(84, 300, ['Some hoje, com', 'a memória fresca.'], 100, destaque=1)
c += texto(84, 530, ['1. Some as vendas de 2026.', '2. Compare com R$ 81 mil.', '3. Passou? Fale com um contador.'], 44, INK, 600)
c += botao(84, 830, 'Salve e mande para um MEI', 590, 36)
c += personagem('mari', 'celular', x=870, pe=1268, altura=500)
c += texto(84, 1080, ['Fontes: Ministério do', 'Empreendedorismo, Câmara', 'dos Deputados e Receita.'], 28, MUT, 500) + assinatura()
salvar(post(c), D + 'quarta-6.png')

# ---------- Quinta 09:00 · funcionalidade: lançamentos recorrentes (Bia, sem tela) ----------
q = rotulo('Na prévia do Gistro')
q += titulo(84, 270, ['O aluguel volta', 'todo mês. Anotar,', 'só uma vez.'], 96, destaque=2)
for i, (r, x) in enumerate([('Todo dia 5', 'Aluguel'), ('Todo dia 10', 'Internet'), ('Todo dia 15', 'Contador')]):
    q += linha(560 + i * 114, r, x, 640, TINT, 200, 36)
q += texto(84, 935, ['Exemplo ilustrativo'], 26, MUT, 600)
q += texto(84, 1010, ['Na prévia, a conta que se repete é', 'cadastrada como lançamento recorrente:', 'uma data a menos para guardar na cabeça.'], 33, INK, 500)
q += personagem('bia', 'aponta', x=890, pe=1268, altura=540, espelhar=True)
q += assinatura()
salvar(post(q), D + 'quinta.png')

# ---------- Sexta 11:00 · bastidores e comunidade: Natal (João, Lúcia e Rafa) ----------
f = rotulo('Feliz Natal')
f += titulo(84, 280, ['Hoje o balcão', 'também descansa.'], 104, destaque=1)
f += texto(84, 510, ['Conta para a gente: qual venda', 'ou cliente marcou o seu ano?'], 44, INK, 600)
f += personagem('joao', 'comemora', x=390, pe=1268, altura=580)
f += personagem('lucia', 'normal', x=640, pe=1268, altura=580)
f += personagem('rafa', 'comemora', x=890, pe=1268, altura=580)
f += assinatura()
salvar(post(f), D + 'sexta.png')

# ---------- Sábado 10:00 · comunidade e datas: dia de trocas (Dona Lúcia) ----------
b = rotulo('Dia de trocas')
b += titulo(84, 270, ['Toda troca mexe', 'no estoque', 'duas vezes.'], 96, destaque=2)
for i, l in enumerate([['O que voltou: confira', 'e dê entrada'], ['O que saiu:', 'dê baixa'],
                       ['A diferença: anote se', 'recebeu ou devolveu']]):
    b += item(560 + i * 150, l, 620)
b += texto(84, 1065, ['Peça com defeito não volta para', 'a prateleira: separe e identifique.'], 32, MUT, 500)
b += personagem('lucia', 'caixa', x=890, pe=1268, altura=540, espelhar=True)
b += assinatura()
salvar(post(b), D + 'sabado.png')

# ---------- Domingo 17:00 · planejamento: a foto do negócio em 31/12 (Carlos) ----------
g = rotulo('Última semana do ano')
g += titulo(84, 270, ['Tire uma foto', 'do seu negócio', 'em 31/12.'], 96, destaque=2)
for i, l in enumerate(['Quanto vendeu em 2026', 'Quanto tem a receber', 'Quanto tem a pagar', 'Quanto tem em estoque']):
    y = 560 + i * 116
    g += f'<rect x="84" y="{y}" width="620" height="100" rx="24" fill="{TINT}"/><circle cx="142" cy="{y+50}" r="30" fill="{LIME}"/>'
    g += f'<text x="142" y="{y+62}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="700" font-size="34" fill="{INK}">{i+1}</text>'
    g += f'<text x="196" y="{y+62}" font-family="Inter" font-weight="600" font-size="34" fill="{INK}">{l}</text>'
g += texto(84, 1082, ['Quatro números anotados no papel.', 'É com eles que 2027 começa.'], 34, INK, 500)
g += personagem('carlos', 'celular', x=890, pe=1268, altura=540)
g += assinatura()
salvar(post(g), D + 'domingo.png')
print('ok')
