# Padrão de pixel art

**Regra única: 24 px de arte por quadrado do mapa.** Quem é maior ganha mais pixels, não `scale` no CSS. Assim um pixel tem o mesmo tamanho em toda a tela.

## Tamanhos

"Hoje" é o que está no `index.html` em 2026-12-29, com o `scale` do CSS que deixa de existir na migração.

| Categoria | Grade | Área desenhada | Vistas | Hoje |
|---|---|---|---|---|
| Herói, mercenário, NPC, guarda | 24×24 | 21 a 23 px de altura | frente, costas, lado | 16×16 (guarda com scale 1.3) |
| Monstro comum | 24×24 | 20 a 23 px de altura | frente, costas, lado | 10×10 |
| Monstro pequeno (rato, kobold, lodinho) | 24×24 | 14 a 16 px, pés na base | frente, costas, lado | 10×10, scale 0.7 |
| Monstro grande (ogro, magma) | 32×32 | grade toda | frente, costas, lado | 10×10, scale 1.3 |
| Chefe | 40×40 | grade toda | frente, costas, lado | 10×10, scale 1.6 |
| Animal da cidade (cão, galinha) | 24×24 | 12 a 18 px, pés na base | as que o jogo usa | 12×12, scale 0.75 |
| Chão, parede, escada, passagem | 24×24 | grade toda, emenda nas bordas | uma | 16×16 |
| Porta, portão, baú, barril, altar, sarcófago, ossos | 24×24 | conforme o objeto | uma por estado | 10×10 |
| Prop de um quadrado | 24×24 | conforme o objeto | uma | 10×10, 12×12 ou 16×16 |
| Prop grande (poço, mural, poste) | 32×32 ou 40×40 | grade toda | uma | 12×12 ou 16×16, scale 1.35 a 1.6 |
| Baú do depósito | 32×32 | grade toda | uma por estado | 10×10, scale 1.35 |
| Árvore | 48×48 | copa e tronco, pés na base | uma | scale 1.35 |
| Prop de vários quadrados (banca, balcão, boca da caverna) | 24 px × quadrados ocupados, mais até 8 px de sobra | conforme o objeto | uma | varia |
| Fonte da praça | 48×48 | grade toda | uma | 24×24, scale 1.9 |
| Item | 24 px por quadrado da mochila: 1×1 = 24×24, 1×3 = 24×72, 2×2 = 48×48, 2×4 = 48×96 | contorno na borda | uma | 24 px por quadrado |
| Retrato | 40×40 | rosto e ombros | uma | 12×12 e 28×28 |

Item tem a densidade do mapa na mochila. No chão, qualquer item comum vira uma bolsa só (`o-bag`), seja um ou vários: item novo não precisa de desenho de chão. Chave e encomenda aparecem com o próprio ícone, encolhido para caber no quadrado.

Todo item sai de `ITEMART`, uma função por `kind`. O `tint` vira uma rampa de 5 tons com `ramp`; `mat` (pano, couro, malha, placas) escolhe a trama e o corte. Qualidade e desgaste entram depois, em `finish`, em manchas de 2 px, sem mexer no contorno: item novo não precisa desenhar esses estados.

Arma e foco de mago mudam de feitio pela raridade e pelo efeito: `bladeLook` escolhe e `BLADES` dá as cores. Veneno é `presa` (verde), Sede é `cristal` (vermelho), raro e muito raro são `safira`, lendário é `sol` (ouro, com a pedra na cor do efeito). Arma nova entra em `BLADES`, em `HELD` (na mão) e na lista de `main` do `dressHero`.

Gente (herói, mercenário, morador, guarda) tem corpo de 24×24 dentro de uma tela 32×32, com os pés na base: a sobra de 4 px de cada lado e 8 px em cima é da arma, do chapéu e da pluma. O bloco `FIG` do `index.html` monta o corpo com a roupa e as armas de cada um, e a classe `.man` mostra a tela na escala certa.

Monstro fica no bloco `MON` do `index.html`, em tela 8 px maior que o corpo (32, 40 ou 48). **Monstro de porte humano (goblin, orc, esqueleto, afogado, kobold, diabrete) usa o mesmo corpo do herói**, `FIG.person`, e só troca pele, orelha, focinho e roupa: desenhado à parte, ele destoa. Bicho, monstro grande e chefe são montados com `blob`, `limb` e `part`. Confira sempre ao lado do herói. Elite tem o tamanho normal e um brilho laranja.

Corpo caído é a vista `x`: deitado, de olhos fechados, braços e pernas largados e **sem arma na mão**. Bicho cai de patas para o ar e gosma murcha. Esqueleto vira pilha de ossos.

Retrato tem 40×40 e só aparece em múltiplo inteiro: 40 px (fila de combate, equipe, altar, arena), 80 px (escolha da equipe, loja, fichas de personagem) e 120 px (contratar mercenário). Caixa de outro tamanho ganha `padding`, nunca `width` quebrado. Ele é desenhado na primeira vez que aparece e fica guardado.

- **Gente e monstro de porte humano:** `FIG.bust`, que recebe as mesmas opções de `FIG.person` (pele, cabelo, barba, capuz, elmo, chapéu, roupa). Trocou a peça no sprite, troca no retrato. Quem decide a cabeça é o item, não a classe: vazia mostra o cabelo, `kind: 'hat'` é chapéu, o resto é capuz, coifa ou elmo. `veil` cobre o rosto com uma máscara da cor do capuz (ladino de capuz e o Odo na masmorra). O rosto do monstro vem do `mug` dele, no bloco `MON`.
- **Bicho pequeno:** a mesma figura desenhada maior (gosma, aranha) ou só a cabeça (rato, lobo, sapo), na tabela `CLOSE`.
- **Monstro grande e chefe:** o alto da vista de frente, sem ampliar.

Farda da guarda da cidade é `FIG.guard`: elmo com pluma, tabardo vermelho e creme com brasão, capa vermelha e alabarda. Só guarda usa, para não se confundir com aventureiro: nenhum item pode dar pluma, tabardo ou alabarda. Morador vira guarda com `look: { guard: true }`.

Coifa de malha é justa na cabeça, fecha em V no queixo e abre num manto sobre os ombros. A trama é de argolas em fileiras, não em xadrez.

Baú sai de `ART.arca`, sempre de lados retos: só madeira (comum), moldura de ferro, moldura de ouro, pano vermelho com caveira (ornamentado) e o do depósito, maior e com alças. O mímico usa a mesma tábua em pé do baú de madeira: mudou um, mude o outro.

Chama não leva contorno: `live()` tira o que o `obj()` pôs em volta dela, senão a borda fica parada enquanto o fogo se mexe.

Mancha no chão (sangue, gosma, lasca de osso) não tem contorno e usa tom escuro, para não competir com os personagens. Cresce a cada golpe no mesmo quadrado: respingo, mancha, poça.

Chão e parede da masmorra saem de `TX`, com uma paleta por bioma em `BTEX`. O desenho continua por 3×3 quadrados (terra, água e topo do muro, 2×2) e só depois se repete. Mais que isso custa quadros por segundo: cada variante é um estilo a mais para o navegador resolver. Bioma novo ganha uma linha em `BTEX`; sem ela, usa a da caverna.

Teia de aranha é um jogo de tiles: basta pôr `'web'` em `S.terrain[k]`, e `webTile` escolhe a peça pelos vizinhos. São 9 peças (cantos, bordas e meio), recortadas de um círculo de 72×72 com os quatro lados espelhados, por isso emendam em qualquer formato e um 3×3 vira uma teia redonda. Teia sozinha usa a peça redonda pequena (`ws`) ou, encostada na parede, a de canto. A teia entra no HTML antes do personagem, para ficar por baixo dele.

Ringue de luta é um jogo de tiles: ponha `'stand'` em `S.terrain[k]` para a arquibancada e `'throne'` para o trono. `standDir` vira a tábua para o lado do chão livre e `fenceAt` escolhe a cerca pelos vizinhos: estaca quadrado sim, quadrado não, e caveira nas pontas que dão para a entrada. A cerca fica por cima de quem está na plateia. Ninguém pisa em nenhum dos dois.

Neblina sai de `HAZE`: rolos de nuvem de 5 tons, contorno claro em cima e escuro embaixo, em 2 quadros. É camada do fundo do quadrado (`--fg`), como a água, para o alcance e a área de perigo continuarem visíveis por cima. O corpo de quem está dentro é recortado por uma máscara (`--hz1` a `--hz3`) a partir de `HAZE_TOP`: rala até o peito, densa só a cabeça, fundo só o topo. Item, cadáver e inimigo na densa ou no fundo viram uma mancha sem forma (`--blob`); o inimigo só ganha corpo depois de levar um golpe naquele combate (`.kn`). A lista de camadas do quadrado (`background-image`) tem posição fixa: cada variável vale uma camada só, senão a folha de 2 quadros da neblina sai espremida. Com ladino na equipe (`#map.cat`), o corpo deixa uma sombra fraca (`--hs1` a `--hs3`) e o resto vira silhueta (`.sunk`). Não pinte nuvem por cima do corpo: a emenda aparece e corta a cabeça de quem está no quadrado de baixo. Não ponha neblina num canvas por cima do mapa nem crie regra de CSS para ela durante o passo: os dois derrubam os quadros por segundo.

Porta, baú, escada, altar, barril, armadilha e enfeite da masmorra são desenhados uma vez, viram uma classe `o-<nome>` com `objCls` e entram no mapa com `pic(nome)`. **Nenhuma imagem repetida vai como data URL no HTML do mapa**, que é refeito a cada passo: use `blobUrl`, que dá uma URL curta.

Já no jogo em 24 px: chão, paredes e móveis da cidade, chão, paredes e objetos da masmorra, itens, gente, cão, galinha, os monstros e os retratos.

## Animação

Gente, equipe, monstros, cão e galinhas têm folha de 40 quadros lado a lado, um por vista: 32 parado (respira duas vezes e pisca uma, em 2,9 s) e 8 andando (4 tempos; um ciclo a cada dois quadrados do mapa). Parado, o corpo desce 1 px e os pés não saem do lugar. A classe `.ani` mostra um quadro por vez e `gait()` escolhe entre parado e andando. Quem tem folha não se inclina ao andar.

A folha sai de 7 poses, montadas por `FIG.film(desenha)`: `{ low }` (soltou o ar), `{ blink }`, `{ step: 0 a 3 }` (0 e 2 com o pé no chão, 1 e 3 com a perna levantada) e a pose de descanso. Em `MON`, a pose do momento está em `P`:

| Corpo | Parado | Andando |
|---|---|---|
| Duas pernas | corpo desce | pernas alternam, braço oposto sobe |
| Quatro patas (`paw`) | corpo desce, rabo mexe | patas em diagonal |
| Aranha | corpo desce entre as pernas | pernas alternam de quatro em quatro |
| Gosma | achata | achata e estica |
| Sapo e mímico | corpo desce, tampa abre | pulam |
| Asa (`flap`) | ponta desce | bate |

`stage()` já desce o corpo: pé novo usa `paw()` ou desconta `down()`, senão afunda no chão. Olho aceso (`EYE`, `HOT`) pisca sozinho; outro olho precisa tratar `P.blink`.

Móveis, chão, manchas e corpos caídos não se mexem. Monstro congelado, retrato e fila usam a imagem parada. `facing()` só entrega a folha pronta: `warm()` monta as que faltam aos poucos, no tempo livre do navegador, para não engasgar o quadro. Não chame `imgs.ani(v)` direto no desenho do mapa.

Na cidade o quadrado não é múltiplo de 24, então quem tem folha usa tamanho próprio: `--fig` (32 px de arte em número inteiro de pixels da tela) para gente e ¾ dele para cão e galinhas, com os pés na base do quadrado. Folha esticada para o quadrado treme a cada quadro.

## Estilo

| Tema | Regra |
|---|---|
| Contorno | 1 px por fora, `#17110f`, sem buraco. Por dentro, só entre partes que se sobrepõem. Chão e parede não têm |
| Tons | 3 a 4 por material; sombra puxa para o frio, luz para o quente |
| Luz | de cima, à esquerda |
| Chão e parede | o chão é sempre mais escuro que a parede, tanto a frente quanto o topo. Única exceção: o lado escuro da parede da caverna |
| Proporção de personagem | cabeça com uns 45% da altura, corpo curto, mãos e arma grandes |
| Transparência | pixel cheio ou vazio, sem meio-termo |

## Arquivos

Um JSON por sprite nesta pasta; `goblin.json` é o modelo do formato (o desenho dele foi trocado no jogo, por destoar do herói). O processo de desenho está em `.claude/skills/sprite/SKILL.md`.

`cidade.png` é o estudo visual da praça neste padrão, gerado por `cidade.html`. Serve de alvo de estilo e não faz parte do jogo.
