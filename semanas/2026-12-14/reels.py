# Reels da semana 2026-12-14 (estilo palavra por palavra). python3 semanas/2026-12-14/reels.py [roteiro|video]
import sys; sys.path.insert(0, 'reels')
from reel_palavra import render, folha, quadro
D = 'semanas/2026-12-14/'

# Terça 15/12 · Dezembro cheio, janeiro apertado (~18 s + encerramento)
janeiro = [
  dict(t0=0.0, t1=2.8, txt='Vendeu bem no Natal? *Cuidado com janeiro.*', tam=132, ritmo=0.14, y=860),
  dict(t0=2.8, t1=6.4, rotulo='Motivo 1 de 3', txt='As compras para o Natal foram *parceladas.*', tam=118, ritmo=0.2, y=760, obj='calendario',
       apoio='Os boletos chegam em janeiro.'),
  dict(t0=6.4, t1=9.6, rotulo='Motivo 2 de 3', txt='A venda no cartão parcelado entra *aos poucos.*', tam=118, ritmo=0.2, y=760, obj='celular'),
  dict(t0=9.6, t1=12.4, rotulo='Motivo 3 de 3', txt='E janeiro costuma *vender menos.*', tam=124, ritmo=0.2, y=760, obj='prateleira'),
  dict(t0=12.4, t1=17.2, txt='Antes de gastar o caixa de dezembro, *some os boletos* de janeiro e fevereiro.', tam=104, ritmo=0.18, y=800, obj='recibo'),
]
# Quinta 17/12 · 3 números antes de fechar o caixa (~17 s + encerramento)
caixa = [
  dict(t0=0.0, t1=3.0, txt='Antes de fechar o caixa no Natal, confira *3 números.*', tam=124, ritmo=0.16, y=820, obj='balcao', obj_t=1.3),
  dict(t0=3.0, t1=5.8, rotulo='1 de 3', txt='O dinheiro *na gaveta.*', tam=136, ritmo=0.2, y=760, obj='dinheiro', apoio='Contado, não estimado.'),
  dict(t0=5.8, t1=8.6, rotulo='2 de 3', txt='O que entrou no *cartão e no Pix.*', tam=124, ritmo=0.2, y=760, obj='celular'),
  dict(t0=8.6, t1=11.6, rotulo='3 de 3', txt='O que saiu da gaveta: *retiradas e pagamentos.*', tam=118, ritmo=0.2, y=760, obj='recibo'),
  dict(t0=11.6, t1=16.6, txt='Não bateu? *Anote a diferença hoje,* não em janeiro.', tam=118, ritmo=0.2, y=800, obj='calculadora'),
]
if __name__ == '__main__':
    if sys.argv[1] == 'roteiro':
        folha(janeiro, [0.0, 0.6, 1.6, 4.2, 5.9, 8.4, 11.2, 13.0, 16.5, 18.6, 19.6, 20.6], D + 'roteiro-reels-terca.png')
        folha(caixa, [0.0, 0.6, 1.9, 4.6, 7.6, 10.6, 12.4, 15.8, 17.4, 18.0, 19.0, 20.0], D + 'roteiro-reels-quinta.png')
    else:
        render(janeiro, D + 'reels-terca.mp4'); quadro(janeiro, 15.5).save(D + 'reels-terca-quadro.png')
        render(caixa, D + 'reels-quinta.mp4'); quadro(caixa, 15.0).save(D + 'reels-quinta-quadro.png')
