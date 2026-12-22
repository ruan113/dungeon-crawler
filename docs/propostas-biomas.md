# Propostas: biomas por trecho de níveis

Hoje o bioma alterna de 2 em 2 (caverna 1–2, tumba 3–4, caverna 5–6…) e o chefe força o bioma dele. A proposta troca isso por **trechos**: um bioma fica fixo por 3–4 níveis e depois sorteia outro.

---

## Regra dos trechos ✅ implementado

- **Trecho = 5 níveis** (1–5, 6–10, 11–15…). O trecho 1 é sempre a Caverna abandonada.
- **O chefe do bioma guarda a escada no último nível do trecho** (5, 10, 15…): mesma quantidade de chefes de antes, e cada bioma fecha com o seu.
- O bioma de cada trecho sai de um **pool que cresce com a profundidade** (tabela abaixo), **sem repetir** o do trecho anterior. Bioma recém-liberado tem peso 2.
- Pool vazio (só um bioma liberado e é o anterior): cai num outro qualquer. Hoje, com só Caverna e Tumba, o jogo alterna caverna/tumba por trecho.
- Ao entrar num trecho novo: aviso no log e fala do líder.
- Inimigos são **por bioma** (`BIOMES[x].foes`): caverna = ratos, goblins, lodo, orcs, ogros; tumba = esqueletos, ratos, lodo e uns goblins saqueadores. A patrulha de esqueletos (evento) só na tumba.
- A Tumba não aparece mais nos níveis 3–4.

---

## Pool por profundidade

| Libera no nível | Bioma | Status |
|---|---|---|
| 1 (fixo, 1–5) | Caverna abandonada | existe |
| 6 | Tumba | existe (chefe: Guardião da Cripta) |
| 6 | Mina dos anões | novo |
| 6 | Esgoto fungoso | novo |
| 11 | Fortaleza orc | novo |
| 11 | Ninho de aranhas | novo |
| 11 | Gruta gelada | novo |
| 16 | Forja vulcânica | novo |
| 16 | Templo afundado | novo |

---

## Os biomas novos

Cada um reaproveita um gerador existente (`genCave` irregular ou `genTomb` salas e corredores) e traz **uma** mecânica de terreno própria. Uma mecânica por bioma basta para mudar o jeito de jogar.

### Mina dos anões (6+)
- **Mapa:** `genTomb` com corredores mais longos e retos (galerias), salas pequenas.
- **Terreno novo:** trilho com **vagonete**. Esbarrar empurra o vagonete pelo trilho até bater; atropela quem estiver no caminho (dano 4–7). Arma de ambiente, como o barril.
- **Terreno novo:** **bolsão de gás**. Invisível até chegar perto (cheiro no log). Fogo ou tocha acesa dentro dele explode igual barril. Lanterna fechada não explode: dá peso à escolha de luz.
- **Inimigos:** goblins (mineiros), ratos, ogros; novo: **Kobold sapador** (planta bomba e foge).
- **Chefe:** **Capataz de ferro** (novo): golem de minério; DEF alta, só cai de verdade com vagonete ou explosão.
- **Saque:** mais minério/ouro; Brom aparece mais aqui.

### Esgoto fungoso (6+)
- **Mapa:** `genCave` com muita água rasa (barulho alto ao andar) e canais de **água funda** (não atravessa; flecha passa).
- **Terreno novo:** **cogumelo de esporo**. Pisar ou bater solta nuvem 3×3: veneno 2 turnos. Fogo queima o cogumelo.
- **Inimigos:** lodos, ratos (muitos); novo: **Sapo-boca** (puxa com a língua a 3 quadrados).
- **Chefe:** Mãe-Lodo (existente, sai da caverna e vem para cá).

### Fortaleza orc (11+)
- **Mapa:** `genTomb` com salas grandes, muitas portas e uma **paliçada** (parede de madeira que queima).
- **Terreno novo:** **tambor de guerra**. Se um orc chega nele alerta, toca: o nível inteiro acorda. Destruir o tambor antes é o objetivo furtivo.
- **Inimigos:** orcs, arqueiros goblins, xamãs, ogros. Mais elites.
- **Chefe:** **Senhor da guerra orc** (novo): grita ordem e os orcs em volta ganham +1 ATK enquanto ele vive.
- **Saque:** mais armas e armaduras de metal (arsenal).

### Ninho de aranhas (11+)
- **Mapa:** `genCave` com bolsões fechados.
- **Terreno:** **teia em massa** (já existe, só muito mais). Fogo queima teia em cadeia.
- **Terreno novo:** **saco de ovos**. Barulho perto (3+) faz eclodir 2–3 aranhinhas.
- **Inimigos:** novos: **Aranha caçadora** (pula 2 quadrados), **Aranhinha** (fraca, em bando). Mais ratos como presas.
- **Chefe:** **Rainha-tecelã** (novo): cospe teia em área anunciada; na fase 2 eclode todos os ovos.
- **Luz:** a Lanterna Fria brilha aqui (aranhas evitam luz fria?). Opcional.

### Gruta gelada (11+)
- **Mapa:** `genCave` com salões amplos.
- **Terreno novo:** **gelo**. Quem pisa desliza até bater em algo. Vale para inimigos: dá para fazer o ogro escorregar para longe.
- **Terreno novo:** **cristal**. Reflete luz: tocha e lanterna iluminam o dobro perto dele.
- **Inimigos:** esqueletos (congelados), ogros; novo: **Lobo branco** (anda em matilha de 3, cerca).
- **Chefe:** **Wyrm de gelo** (novo, jovem): sopro em cone anunciado que congela (perde 1 turno).

### Forja vulcânica (16+)
- **Mapa:** `genCave` com rios de **lava** (não atravessa; empurrão para dentro mata quase tudo).
- **Terreno novo:** **chão quente** em volta da lava: 1 de dano por turno parado.
- **Inimigos:** orcs ferreiros; novos: **Diabrete** (voa sobre lava, atira fogo), **Golem de magma** (explode ao morrer).
- **Chefe:** **Mestre-forja** (novo): martela a bigorna e abre lava em linha anunciada.
- **Saque:** melhor chance de arma com afixo; Brom com estoque melhor.

### Templo afundado (16+)
- **Mapa:** `genTomb` com salas simétricas e metade alagada.
- **Terreno novo:** **maré**. A cada ~30 turnos a água sobe 1 faixa: água rasa vira funda, chão vira rasa. Pressiona a pegar o saque e descer.
- **Inimigos:** esqueletos blindados, mímicos (mais); novo: **Afogado** (morto-vivo, invisível na água funda até atacar).
- **Chefe:** Guardião da Cripta (existente, sai da tumba e vem para cá) ou um novo **Sacerdote abissal**.

---

## Caverna e Tumba depois do 16

Para o pool não ficar só com os biomas novos no fundo: Caverna e Tumba voltam como **variantes "profundas"** (mesmo gerador, pool de inimigos do nível atual, 1 terreno extra de outro bioma, ex.: caverna com gelo). Custo baixo, dá variedade.

---

## Ordem de implementação recomendada

Tudo implementado ✅: regra dos trechos, Mina, Esgoto, Fortaleza, Ninho, Gruta, Forja e Templo, cada um com seu chefe. As variantes "profundas" de Caverna e Tumba ficaram simples: a Caverna volta ao sorteio a partir do 16 (e a Tumba segue no sorteio), sem terreno extra de outro bioma.

Mudanças em relação ao texto acima:
- Mina: kobold larga a bomba no próprio quadrado e foge (explode em 2 turnos). O Capataz tem DEF 5; explosão e vagonete dão dano dobrado nele.
- Esgoto: o cogumelo de esporo é terreno (pisou, estoura), não objeto.
- Gruta: cristal é fonte de luz (raio 3), não reflete a tocha.
- Forja: o Mestre-forja abre uma trilha de **fogo** (não lava, para não fechar caminho). Calor ao lado da lava: 1 de dano a cada 3 turnos parado.
- Templo: o Sacerdote é um chefe novo (não o Guardião); a onda dele alaga o chão em volta.
- Mapa vivo (só enfeite): ratinhos, morcegos, gotas, cogumelos que brilham, neblina, aranhinhas da teia, fogueiras apagadas, camas improvisadas, ossadas, trilhos quebrados e vagonetes tombados.

Decidido: chefe no último nível de cada trecho, trecho de 5 níveis; trecho 1 com o Dentuço no 5; Tumba fora dos níveis 3–4.
