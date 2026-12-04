# Artes da semana 2026-12-14. python3 semanas/2026-12-14/gerar.py
import sys; sys.path.insert(0, 'kit')
from gistro_kit import *
from carrossel import *
from PIL import Image
D = 'semanas/2026-12-14/'

# ---------- Segunda 12:00 · carrossel: 2ª parcela do 13º (5 telas) ----------
T = 5
s = rotulo('13º salário') + pagina(1, T)
s += titulo(84, 300, ['A 2ª parcela', 'do 13º vence', 'sexta, 18/12.'], 118, destaque=2)
s += texto(84, 730, ['O dia 20 cai num domingo,', 'então o prazo antecipa.'], 46, INK, 600)
s += objeto('calendario', 600, 800, 0.95) + arraste(1040, 84) + assinatura()
salvar(post(s), D + 'segunda-1.png')

s = rotulo('O que é') + pagina(2, T)
s += titulo(84, 330, ['É o que falta', 'pagar do 13º.'], 104, destaque=1)
s += texto(84, 600, ['A 2ª parcela é o 13º do ano inteiro', 'menos o que já foi pago na 1ª parcela', 'e menos os descontos.'], 42, INK, 500)
s += objeto('recibo', 600, 820, 0.9) + assinatura()
salvar(post(s), D + 'segunda-2.png')

s = rotulo('A conta') + pagina(3, T)
s += titulo(84, 280, ['Como chegar', 'ao valor'], 96, destaque=1)
linhas = [('', '13º do ano'), ('−', '1ª parcela já paga'), ('−', 'INSS'), ('−', 'IR, quando houver')]
y = 440
for sinal, txt in linhas:
    s += f'<rect x="84" y="{y}" width="912" height="104" rx="24" fill="{TINT}"/>'
    s += f'<text x="130" y="{y+70}" font-family="Inter Display, Inter" font-weight="700" font-size="56" fill="{INK}">{sinal}</text>'
    s += f'<text x="200" y="{y+67}" font-family="Inter" font-weight="600" font-size="42" fill="{INK}">{txt}</text>'
    y += 124
s += f'<rect x="84" y="{y+10}" width="912" height="110" rx="24" fill="{LIME}"/>'
s += f'<text x="130" y="{y+84}" font-family="Inter Display, Inter" font-weight="700" font-size="56" fill="{INK}">=</text>'
s += f'<text x="200" y="{y+82}" font-family="Inter Display, Inter" font-weight="700" font-size="50" fill="{INK}">2ª parcela</text>'
s += texto(84, y + 190, ['Os descontos saem todos nela, por isso', 'a 2ª costuma ser menor que a 1ª.'], 36, MUT, 500)
s += assinatura()
salvar(post(s), D + 'segunda-3.png')

s = rotulo('Quem entrou no ano') + pagina(4, T)
s += titulo(84, 330, ['Entrou no meio', 'do ano?'], 104, destaque=1)
s += texto(84, 590, ['O 13º é proporcional: 1/12 do salário', 'por mês trabalhado. O mês com 15 dias', 'ou mais de trabalho conta inteiro.'], 42, INK, 500)
s += objeto('calculadora', 600, 800, 0.95) + assinatura()
salvar(post(s), D + 'segunda-4.png')

s = pagina(5, T)
s += titulo(84, 330, ['Separe o valor', 'hoje e pague', 'até sexta.'], 104, destaque=2)
s += texto(84, 700, ['Comissão, hora extra e outras variáveis', 'mudam a conta. Na dúvida, confirme', 'os valores com o seu contador.'], 40, INK, 500)
s += botao(84, 960, 'Salve para conferir até sexta', 620, 34) + assinatura()
salvar(post(s), D + 'segunda-5.png')

# ---------- Terça 15:00 · checklist da semana do Natal ----------
c = rotulo('Checklist')
c += titulo(84, 270, ['Semana do Natal:', 'checklist da loja'], 92, destaque=1)
for i, it in enumerate([['Troco separado para os', 'dias de pico'], ['Os mais vendidos contados', 'e repostos'],
                        ['Horário especial avisado', 'aos clientes'], ['Regra de troca combinada', 'e escrita'],
                        ['Caixa fechado e conferido', 'todo dia']]):
    c += item(440 + i * 150, it)
c += assinatura()
salvar(post(c), D + 'terca.png')

# ---------- Quarta 12:00 · dezembro de quem tem loja ----------
q = rotulo('Dezembro na loja')
q += titulo(84, 270, ['Dezembro de', 'quem tem loja:'], 96, destaque=1)
horas = [('8h', ['Abre a loja com a lista', 'do que repor']), ('12h', ['Almoça em pé, entre um', 'cliente e outro']),
         ('19h', ['Fecha a porta, mas', 'não o dia']), ('22h', ['Confere o caixa e as', 'vendas no cartão'])]
for i, (h, t) in enumerate(horas):
    y = 440 + i * 165
    q += f'<rect x="84" y="{y}" width="150" height="92" rx="46" fill="{LIME if i == 3 else TINT}"/>'
    q += f'<text x="159" y="{y+62}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="700" font-size="48" fill="{INK}">{h}</text>'
    q += texto(268, y + 38, t, 38, INK, 600)
q += texto(84, 1140, ['Marque quem vive esse dezembro com você.'], 34, MUT, 600)
q += personagem('lucia', 'caixa', x=900, pe=1100, altura=430, espelhar=True)
q += assinatura()
salvar(post(q), D + 'quarta.png')

# ---------- Quinta 09:00 · tela em destaque: conta a pagar no recebimento ----------
crop = Image.open('telas/recebimento-itens-nota-conta.png').crop((48, 900, 712, 1094))
crop.save(D + 'tela-recebimento-conta.png')
r = rotulo('Na prévia do Gistro')
r += titulo(84, 270, ['A mercadoria chegou.', 'O boleto já', 'fica anotado.'], 88, destaque=2)
r += janela(84, 560, 912, D + 'tela-recebimento-conta.png')
hj = 912 * crop.size[1] / crop.size[0]
k = 912 / crop.size[0]
r += marcar(84 + 28 * k - 10, 560 + 44 + 106 * k - 10, 292 * k + 20, 64 * k + 20)
r += texto(84, 560 + 44 + hj + 90, ['Ao registrar o recebimento, você cria a conta a', 'pagar ali mesmo ou vincula uma que já existe.', 'Imagem da prévia, com dados de demonstração.'], 34, INK, 500)
r += assinatura()
salvar(post(r), D + 'quinta.png')

# ---------- Sexta 11:00 · carrossel: 5 tarefas entre o Natal e o Ano-Novo (6 telas) ----------
T = 6
c = rotulo('Fim de ano') + pagina(1, T)
c += titulo(84, 300, ['Entre o Natal e', 'o Ano-Novo:', '5 tarefas.'], 112, destaque=2)
c += texto(84, 720, ['Para começar janeiro', 'sem susto.'], 48, INK, 600)
c += objeto('calendario', 620, 820, 0.9) + arraste(1040, 84) + assinatura()
salvar(post(c), D + 'sexta-1.png')

def tarefa(n, tit, linhas, obj, nome, extra=''):
    m = pagina(n + 1, T) + rotulo(f'Tarefa {n} de 5')
    m += grande(84, 360, f'{n}.', 200, LIME)
    m += titulo(84, 520, tit, 100, destaque=len(tit) - 1)
    y = 520 + len(tit) * 112 + 40
    m += texto(84, y, linhas, 40, INK, 500)
    m += (objeto(obj, 680, 960, 0.8) if obj else '') + extra + assinatura()
    salvar(post(m), D + nome)

tarefa(1, ['Conte o', 'estoque.'], ['Com a prateleira mais vazia depois', 'do Natal, a contagem é mais rápida.'], 'prateleira', 'sexta-2.png')
tarefa(2, ['Separe o que', 'encalhou.'], ['O que sobrou das festas pode virar', 'promoção de janeiro.'], 'etiqueta', 'sexta-3.png')
tarefa(3, ['Liste os boletos', 'de janeiro.'], ['Compras parceladas, aluguel e', 'fornecedores, com data e valor.'], 'recibo', 'sexta-4.png')
tarefa(4, ['Reserve', 'o imposto.'], ['No Simples Nacional e no MEI, o DAS', 'de dezembro vence em 20 de janeiro.'], 'cofrinho', 'sexta-5.png')
tarefa(5, ['Mande dezembro', 'ao contador.'], ['Vendas, compras, notas e extratos', 'do mês, tudo junto.'], None, 'sexta-6.png',
       botao(84, 1010, 'Salve para fazer no dia 26', 600, 34))
print('ok')
