# Semana de 28/12/2026 a 03/01/2027: posts que explicam e mostram o Gistro.
# Telas: capturas da prévia (painel, conta de demonstração) e do site (ilustrações do Empório Bem-te-vi),
# feitas em 21/12 pelo Claude Code. Uso: python3 semanas/2026-12-28/gerar.py
import sys; sys.path.insert(0, 'kit')
from PIL import Image
from gistro_kit import *
from gistro_kit import _data
from carrossel import *
from stories_modelos import _fim, _rot

D = 'semanas/2026-12-28/'; T = D + 'telas/'

def tela(x, y, w, img, borda=True, raio=22, hmax=None):
    iw, ih = Image.open(img).size; h = w * ih / iw
    if hmax and h > hmax: h = hmax; w2 = h * iw / ih; x = x + (w - w2) / 2; w = w2
    cid = f't{int(x)}{int(y)}{int(w)}'
    s = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{raio}"/></clipPath>'
    s += f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{_data(img)}" clip-path="url(#{cid})" preserveAspectRatio="none"/>'
    if borda: s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{raio}" fill="none" stroke="{LINE}" stroke-width="3"/>'
    return s, h

def selo(x, y, txt='Em preparação'):
    w = 32 * 0.56 * len(txt) + 64
    return (f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="29" fill="{TINT}" stroke="{LIME}" stroke-width="3"/>'
            f'<circle cx="{x+30}" cy="{y+29}" r="9" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x+30} {y+23} L{x+30} {y+29} L{x+35} {y+32}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<text x="{x+50}" y="{y+39}" font-family="Inter" font-weight="700" font-size="28" fill="{INK}">{txt}</text>')

def demo(y):
    return texto(84, y, ['Prévia do Gistro, com dados de demonstração.'], 30, MUT, 500)

# ---------- Seg 28/12: O que é o Gistro (8 cartões) ----------
N = 8
s = rotulo('Conheça o Gistro') + pagina(1, N)
s += titulo(84, 300, ['O que é', 'o Gistro?'], 120, destaque=1)
s += texto(84, 640, ['Contas, estoque e documentos', 'da sua loja, num lugar só.'], 48, INK, 600)
t, _ = tela(84, 760, 912, T + 'site-financeiro-zoom.png', hmax=340); s += t
s += arraste() + assinatura()
salvar(post(s), D + 'seg-1.png')

s = rotulo('O que é') + pagina(2, N)
s += titulo(84, 300, ['Um sistema de gestão', 'para pequenos', 'negócios.'], 88, destaque=2)
s += texto(84, 640, ['Funciona no navegador, para MEIs e', 'microempresas que querem organizar', 'contas, estoque e notas sem depender', 'de planilhas soltas.'], 40, MUT)
for i, n in enumerate(['Mercearia', 'Padaria', 'Loja de roupas', 'Salão', 'Oficina', 'Serviços']):
    x = 84 + (i % 3) * 312; y = 900 + (i // 3) * 110
    s += f'<rect x="{x}" y="{y}" width="290" height="84" rx="42" fill="{TINT}"/>'
    s += f'<text x="{x+145}" y="{y+54}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="34" fill="{INK}">{n}</text>'
s += assinatura()
salvar(post(s), D + 'seg-2.png')

s = rotulo('Um só lugar') + pagina(3, N)
s += titulo(84, 280, ['Cinco áreas.', 'Um só lugar.'], 104, destaque=1)
areas = [('Financeiro', 'Contas a pagar e a receber', False), ('Estoque', 'Saldo, mínimo e aviso de estoque baixo', False),
         ('Documentos', 'Notas e comprovantes', True), ('Relatórios', 'Por categoria e por período', False),
         ('WhatsApp', 'Consultas pela conversa', True)]
for i, (a, d, prep) in enumerate(areas):
    y = 540 + i * 128
    s += f'<rect x="84" y="{y}" width="912" height="108" rx="24" fill="{TINT}"/>'
    s += f'<text x="124" y="{y+50}" font-family="Inter" font-weight="700" font-size="38" fill="{INK}">{a}</text>'
    s += f'<text x="124" y="{y+88}" font-family="Inter" font-size="30" fill="{MUT}">{d}</text>'
    if prep: s += selo(680, y + 25)
s += assinatura()
salvar(post(s), D + 'seg-3.png')

s = rotulo('Financeiro') + pagina(4, N)
s += titulo(84, 280, ['O que entra, o que sai', 'e o que vence.'], 80, destaque=1)
s += texto(84, 520, ['Saldo, contas a pagar e a receber', 'e o saldo projetado na mesma tela.'], 40, MUT)
t, h = tela(84, 680, 912, T + 'site-financeiro-zoom.png', hmax=470); s += t
s += demo(680 + h + 50) + assinatura()
salvar(post(s), D + 'seg-4.png')

s = rotulo('Estoque') + pagina(5, N)
s += titulo(84, 280, ['Saiba o que', 'precisa repor.'], 96, destaque=1)
s += texto(84, 540, ['Estoque atual e mínimo de cada produto,', 'com aviso de estoque baixo.'], 40, MUT)
t, h = tela(84, 680, 912, T + 'site-estoque-zoom.png', hmax=470); s += t
s += demo(680 + h + 50) + assinatura()
salvar(post(s), D + 'seg-5.png')

s = rotulo('Documentos e relatórios') + pagina(6, N)
s += titulo(84, 280, ['A nota e o', 'resultado do mês.'], 88, destaque=1)
t, h = tela(84, 480, 912, T + 'site-documentos-zoom.png', hmax=270); s += t
s += selo(84, 480 + h + 24) + texto(400, 480 + h + 64, ['Você confere a nota antes de registrar.'], 30, MUT)
y2 = 480 + h + 130
t, h2 = tela(84, y2, 912, T + 'site-relatorios-zoom.png', hmax=1190 - y2); s += t
s += assinatura()
salvar(post(s), D + 'seg-6.png')

s = rotulo('Onde estamos') + pagina(7, N)
s += titulo(84, 280, ['O Gistro está', 'em construção.'], 96, destaque=1)
s += texto(84, 520, ['Já dá para testar na prévia:'], 40, INK, 700)
for i, l in enumerate(['Contas a pagar e a receber', 'Resumo financeiro e relatórios', 'Estoque com alerta de mínimo']):
    s += item(570 + i * 145, [l])
s += selo(84, 1015)
s += texto(84, 1125, ['Leitura de notas, WhatsApp, recebimentos,', 'contagens, reposição, equipe e permissões.'], 34, MUT)
s += assinatura()
salvar(post(s), D + 'seg-7.png')

s = rotulo('Lista de espera') + pagina(8, N)
s += titulo(84, 300, ['Quer testar', 'antes de todo', 'mundo?'], 112, destaque=2)
s += texto(84, 720, ['Entre na lista de espera pelo', 'link da bio do @seugistro.'], 44, INK, 600)
s += botao(84, 880, 'Sem custo e sem compromisso', 640, 34)
s += assinatura()
salvar(post(s), D + 'seg-8.png')

# ---------- Qua 30/12: visão geral (2 cartões) ----------
s = rotulo('Visão geral') + pagina(1, 2)
s += titulo(84, 280, ['Quanto sobra depois', 'do que vence?'], 80, destaque=1)
s += texto(84, 520, ['O dinheiro de hoje e como ele fica', 'com as contas que já estão marcadas.'], 40, MUT)
t, h = tela(84, 640, 912, T + 'painel-saldo-grafico.png', hmax=500); s += t
s += demo(640 + h + 45) + assinatura()
salvar(post(s), D + 'qua-1.png')

s = rotulo('Visão geral') + pagina(2, 2)
s += titulo(84, 280, ['E o que precisa', 'de você hoje.'], 92, destaque=1)
s += texto(84, 530, ['Contas vencidas, valores a receber', 'atrasados e produtos acabando.'], 40, MUT)
t, h = tela(84, 680, 912, T + 'painel-atencao.png'); s += t
s += demo(680 + h + 45) + assinatura()
salvar(post(s), D + 'qua-2.png')

# ---------- Sáb 02/01: estoque (2 cartões) ----------
s = rotulo('Estoque') + pagina(1, 2)
s += titulo(84, 280, ['O estoque avisa', 'antes de faltar.'], 92, destaque=1)
s += texto(84, 530, ['Cada produto tem um mínimo. Quando', 'chega nele, aparece o aviso.'], 40, MUT)
t, h = tela(84, 680, 912, T + 'painel-estoque-alertas.png'); s += t
s += demo(680 + h + 45) + assinatura()
salvar(post(s), D + 'sab-1.png')

s = rotulo('Estoque') + pagina(2, 2)
s += titulo(84, 280, ['E mostra quanto', 'falta repor.'], 92, destaque=1)
t, h = tela(84, 520, 912, T + 'painel-produto-zerado.png', hmax=480); s += t
s += texto(84, 520 + h + 70, ['Tem agora, mínimo e quanto comprar,', 'sem fazer a conta de cabeça.'], 40, INK, 600)
s += demo(520 + h + 190) + assinatura()
salvar(post(s), D + 'sab-2.png')

# ---------- Stories (18h nos dias de post) ----------
salvar_story(_fim(_rot('Post novo') + titulo(84, 470, ['O que é', 'o Gistro?'], 104, destaque=1)
    + texto(84, 760, ['Contas, estoque e documentos da', 'sua loja num lugar só. Veja no feed.'], 40, MUT)
    + botao(84, 1000, 'Lista de espera: link na bio', 720, 38)), D + 'story-seg.png')
t, h = tela(84, 820, 912, T + 'painel-saldo-grafico.png')
salvar_story(_fim(_rot('Você sabia?') + titulo(84, 470, ['O Gistro mostra', 'o saldo projetado.'], 84, destaque=1)
    + texto(84, 700, ['O saldo de hoje menos o que já vai vencer.'], 38, MUT) + t), D + 'story-qua.png')
t, h = tela(84, 760, 912, T + 'painel-contas-a-receber-compacta.png')
salvar_story(_fim(_rot('Contas') + titulo(84, 470, ['A pagar e a receber', 'na mesma tela.'], 80, destaque=1)
    + t + botao(84, 760 + h + 60, 'Lista de espera: link na bio', 720, 38)), D + 'story-sex.png')
t, h = tela(84, 780, 912, T + 'painel-produto-zerado.png')
salvar_story(_fim(_rot('Você sabia?') + titulo(84, 470, ['O Gistro calcula', 'quanto falta repor.'], 84, destaque=1)
    + t + texto(84, 780 + h + 70, ['Mínimo menos o que tem agora.'], 40, MUT)), D + 'story-sab.png')
print('ok')

# ---------- Sex 01/01: dica do Muse "O ano virou. As contas, não." (textos do Muse, arte no kit) ----------
s = rotulo('Virada de ano') + pagina(1, 4)
s += titulo(84, 300, ['O ano virou.', 'As contas, não.'], 104, destaque=1)
s += texto(84, 520, ['Três conferências para começar', 'janeiro sem surpresa.'], 42, MUT)
for i, (m, d, cheio) in enumerate([('DEZ', '31', False), ('JAN', '01', True), ('JAN', '02', False)]):
    x = 84 + i * 300
    s += f'<rect x="{x}" y="700" width="270" height="270" rx="28" fill="{INK if cheio else "#fff"}" stroke="{INK}" stroke-width="4"/>'
    s += f'<text x="{x+34}" y="770" font-family="Inter" font-weight="700" font-size="34" fill="{LIME if cheio else MUT}">{m}</text>'
    s += f'<text x="{x+30}" y="910" font-family="Inter Display, Inter" font-weight="700" font-size="120" fill="{"#fff" if cheio else INK}">{d}</text>'
s += arraste() + assinatura()
salvar(post(s), D + 'sex-1.png')

s = rotulo('1. O que ficou') + pagina(2, 4)
s += titulo(84, 300, ['Liste o que vence', 'nos primeiros dias.'], 88, destaque=1)
for i, l in enumerate(['Fornecedor', 'Equipe', 'Loja']):
    s += item(560 + i * 160, [l])
s += texto(84, 1080, ['O que ficou de dezembro não espera', 'a loja voltar ao ritmo.'], 40, MUT)
s += assinatura()
salvar(post(s), D + 'sex-2.png')

s = rotulo('2. O que entra') + pagina(3, 4)
s += titulo(84, 300, ['Separe o que você', 'já tem para receber', 'do que é expectativa.'], 80, destaque=2)
s += f'<rect x="84" y="640" width="912" height="190" rx="28" fill="{TINT}" stroke="{LIME}" stroke-width="4"/>'
s += texto(130, 720, ['Já está marcado'], 48, INK, 700) + texto(130, 780, ['Valor e vencimento definidos.'], 36, MUT)
s += f'<rect x="84" y="870" width="912" height="190" rx="28" fill="#fff" stroke="{INK}" stroke-width="3"/>'
s += texto(130, 950, ['Ainda é expectativa'], 48, INK, 700) + texto(130, 1010, ['Não conte como dinheiro em caixa.'], 36, MUT)
s += assinatura()
salvar(post(s), D + 'sex-3.png')

s = rotulo('3. Veja os dois lados') + pagina(4, 4)
s += titulo(84, 300, ['A pagar e a receber,', 'num lugar só.'], 84, destaque=1)
t, h = tela(84, 480, 912, T + 'painel-contas-a-receber-compacta.png', hmax=430); s += t
s += demo(480 + h + 50)
s += texto(84, 480 + h + 125, ['Você enxerga a semana antes', 'de ela apertar.'], 42, INK, 700)
s += assinatura()
salvar(post(s), D + 'sex-4.png')
print('sex ok')
