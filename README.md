# Clique e Corte — Texturas

As texturas dos acabamentos (os padrões de MDF e as lâminas) que o plugin
Clique e Corte para o SketchUp baixa quando um padrão entra na lista da
empresa. Publicado em https://texturas.cliqueecorte.com.br/ .

- `lista.json` — a lista das texturas (o id do acabamento, o arquivo, a
  medida real que a imagem mostra).
- `texturas/` — as imagens (as madeiras e os desenhos da Arauco e da
  Duratex com 3.000 pontos, da imagem de 4.096 do fabricante; as outras até
  1.600).
- `ferramentas/conferir.py` — a conferência, a cada envio (o GitHub
  Actions): cada imagem com a soma da lista, sem espelho, sem emenda numa
  medida menor que 2 m e com pelo menos 0,25 ponto por mm.

As imagens são dos fabricantes, que as publicam para os projetistas:
a Guararapes (a pasta de texturas do site dela), a Arauco, a Duratex e a
Eucatex (a imagem do padrão na página de cada produto). A Eulide não
publica texturas: as lâminas dela vêm das fotos da folha de lâmina natural
inteira da LamiBrasil — 4 folhas de uns 30 cm lado a lado, como a lâmina
avulsa, sem espelho e com as pontas emendadas sem corte.

Na lista: 378 imagens para 447 acabamentos do catálogo
(o mesmo padrão em MDF e em MDP leva a mesma imagem). Cada uma com a medida
real que mostra (mm), o veio e a soma (sha256) que o plugin confere.
