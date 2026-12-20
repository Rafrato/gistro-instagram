# Reels da semana 2026-12-21 (estilo palavra por palavra, reels/ESTILO.md).
# python3 semanas/2026-12-21/reels.py roteiro|video   (a partir da raiz do repositório)
import sys; sys.path.insert(0, 'reels')
from reel_palavra import render, folha, quadro
D = 'semanas/2026-12-21/'

# Terça 22/12 · Depois do Natal, não reponha tudo (16 s + encerramento)
repor = [
  dict(t0=0.0, t1=2.5, txt='Depois do Natal, *não reponha tudo.*', tam=136, ritmo=0.15, y=860, obj='caixa', obj_t=1.1),
  dict(t0=2.5, t1=5.8, rotulo='1 de 3', txt='Acabou e vende o ano todo? *Reponha primeiro.*', tam=118, ritmo=0.17, y=850, obj='prateleira'),
  dict(t0=5.8, t1=9.0, rotulo='2 de 3', txt='Acabou, mas era só do Natal? *Não compre mais.*', tam=118, ritmo=0.17, y=850, obj='calendario'),
  dict(t0=9.0, t1=12.0, rotulo='3 de 3', txt='Sobrou? *Venda antes* de comprar mais.', tam=124, ritmo=0.18, y=800, obj='etiqueta'),
  dict(t0=12.0, t1=16.0, txt='Na prévia do Gistro, a lista mostra *quanto falta* para cada produto voltar ao mínimo.', tam=100, ritmo=0.14, y=800, obj='recibo'),
]
# Quinta 24/12 · Quanto o seu negócio te pagou em 2026? (16,4 s + encerramento)
salario = [
  dict(t0=0.0, t1=2.6, txt='Quanto o seu negócio *te pagou* em 2026?', tam=132, ritmo=0.14, y=840, obj='dinheiro', obj_t=1.3),
  dict(t0=2.6, t1=5.6, txt='Não é o que vendeu. É o que *foi para você.*', tam=118, ritmo=0.16, y=800),
  dict(t0=5.6, t1=8.2, rotulo='1 de 3', txt='Escolha *um valor fixo* por mês.', tam=128, ritmo=0.18, y=800, obj='calculadora', apoio='Que o caixa consiga pagar.'),
  dict(t0=8.2, t1=10.6, rotulo='2 de 3', txt='Marque *um dia* para receber.', tam=128, ritmo=0.18, y=760, obj='calendario'),
  dict(t0=10.6, t1=13.0, rotulo='3 de 3', txt='Tirou fora disso? *Anote.*', tam=132, ritmo=0.18, y=760, obj='recibo'),
  dict(t0=13.0, t1=16.4, txt='Em 2027, coloque *você* na lista de contas a pagar.', tam=112, ritmo=0.16, y=780, obj='cofrinho'),
]
if __name__ == '__main__':
    if sys.argv[1] == 'roteiro':
        folha(repor, [0.0, 0.6, 1.6, 2.3, 4.0, 5.6, 7.2, 8.8, 11.6, 13.0, 15.6, 18.5], D + 'roteiro-reels-terca.png')
        folha(salario, [0.0, 0.6, 1.6, 2.4, 5.3, 7.9, 10.4, 12.8, 14.2, 16.0, 17.2, 19.0], D + 'roteiro-reels-quinta.png')
    else:
        render(repor, D + 'reels-terca.mp4'); quadro(repor, 8.6).save(D + 'reels-terca-quadro.png')
        render(salario, D + 'reels-quinta.mp4'); quadro(salario, 7.9).save(D + 'reels-quinta-quadro.png')
