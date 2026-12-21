# Propostas: portas, salas, baús, vendedor e boss

Objetivo: dar suspense à exploração. Hoje tudo fica à vista no mesmo campo aberto: inimigos, ouro e até o vendedor. A ideia central é **a porta fechada**. Você não sabe o que tem atrás até abrir, e abrir tem custo e risco.

Cada seção traz a proposta, como ela usa o que já existe no jogo (cone de visão, barulho, furtividade, painel de saque, biomas caverna/tumba) e as decisões que ficam com você. A ordem de implementação recomendada está no fim.

---

## 1. Portas e salas fechadas (a base de tudo) ✅ implementado

### Como funciona
- **Porta** é um quadrado novo do mapa. Fechada, ela bloqueia a passagem **e a visão**: o cone da Ilda para nela, igual a uma parede.
- **Abrir:** esbarrar na porta ou apertar **E** na frente dela. Gasta 1 turno e faz **barulho 2** (dobradiça rangendo). Quem estiver dentro e não estiver dormindo ouve.
- Depois de aberta, a porta fica aberta e vira chão com um batente (sprite de porta aberta).
- **Porta trancada:** precisa de **chave** (silencioso, 1 turno) ou de **arrombar** (3 turnos seguidos, barulho 5: acorda meio nível).

### Ouvir à porta: a pista antes de abrir ❌ descartado (decisão do Ruan: roubado demais)
Com a Ilda colada na porta, **E segurado** (ou um botão "Ouvir" na barra) gasta 1 turno e dá uma pista vaga no log e num balão da Ilda:

| O que tem atrás | Pista (exemplos) |
|---|---|
| Nada / sala vazia | "Silêncio." |
| Grupo de inimigos | "Vozes... muitas." / "Passos para lá e para cá." |
| Inimigo forte | "Uma respiração pesada." / "Algo grande se mexe." |
| Mortos-vivos | "Ossos estalando." |
| Baú do tesouro | "Nada... mas cheira a poeira velha e cera." |
| Vendedor | "Alguém cantarolando." / "Moedas tilintando." |
| Armadilha | "Silêncio." (mente: armadilha parece sala vazia) |

A pista não é 100% confiável: uns 15% das vezes ela vem como "Não dá para ouvir nada". Isso mantém o suspense sem virar loteria cega.

### O que tem atrás da porta (sorteio por sala) ✅ implementado
Proposta de pesos iniciais, ajustados pela profundidade:

| Conteúdo | Nível 1–3 | Nível 4+ |
|---|---|---|
| Sala vazia com um pouco de ouro/item | 30% | 20% |
| Baú do tesouro (com ou sem guarda) | 20% | 20% |
| Grupo de inimigos (3–5) | 20% | 25% |
| Inimigo forte (elite: versão maior/mais forte de um tipo, com nome) | 10% | 15% |
| Vendedor | 10% | 8% |
| Santuário (cura ou bênção temporária) | 5% | 5% |
| Armadilha (dardos, desabamento, gás) | 5% | 7% |

**Inimigos dentro de salas começam dormindo** (zzz em cima do sprite). Isso cria a escolha:
- entrar em silêncio e dar ataque surpresa (adaga ×4 brilha aqui);
- ou fechar a porta e ir embora.

Barulho perto (porta rangendo, armadura de placas) tem chance de acordá-los.

### Gerador de mapa ✅ implementado
- **Tumba:** já tem salas e corredores. Cada sala com 1–2 entradas ganha porta nas entradas. A sala da escada e a sala inicial ficam sem porta.
- **Caverna:** depois do autômato, procurar **bolsões com uma única entrada estreita** (largura 1). A porta vai nesse gargalo, como uma passagem fechada com tábuas. Na caverna, as portas são de madeira rústica; na tumba, de pedra/ferro.
- Meta: **3–6 salas fechadas por nível**. O resto do mapa continua aberto, com patrulhas, como hoje.

---

## 2. Tipos de sala ✅ implementado

| Sala | O que tem | Identidade |
|---|---|---|
| **Acampamento do vendedor** | Vendedor, fogueira, sem inimigos | Zona segura: inimigos não atravessam a porta da sala. Lugar para respirar. |
| **Sala do tesouro** | Baú bom + guarda (elite ou grupo) | O baú é visível da porta: a recompensa está ali, o risco também. |
| **Sala secreta** | Baú raro, santuário ou atalho | Escondida atrás de parede falsa (ver abaixo). |
| **Cripta** (só tumba) | Sarcófagos | Ao chegar perto, 1–3 sarcófagos abrem e saem esqueletos. Saque melhor nos sarcófagos. |
| **Arsenal** | 2–3 armas/armaduras no chão | Sem baú, mas equipamento garantido; às vezes guardado. |
| **Santuário** | Altar | E no altar: cura total **ou** bênção por 50 turnos (+1 ATQ, +1 visão…). Um uso por altar. |
| **Sala armadilha** | Nada de bom | Ao entrar: dardos, desabamento que fecha a porta atrás, ou gás que tira visão. Pista: "Silêncio" demais. |

### Sala secreta ✅ implementado
- 1 por nível, com 40% de chance.
- A entrada é uma **parede falsa**: parece parede normal, mas com uma **rachadura sutil** no sprite (face de tijolo com uma linha diferente). Quem presta atenção vê.
- **Descobrir:** esbarrar na parede rachada 2 vezes (ou um botão "Procurar" que examina as 8 paredes em volta, 1 turno). A parede desmorona com barulho 3.
- A Ilda comenta quando passa perto de uma: "Essa parede... tem vento passando." Assim o jogador que não presta atenção ainda tem chance.

---

## 3. Baús ✅ implementado

### Tipos

| Baú | Abrir | Dentro |
|---|---|---|
| **Madeira** | E, 1 turno, barulho 1 | 1–3 itens, chance normal de qualidade + ouro |
| **Ferro (trancado)** | chave ou arrombar (3 turnos, barulho 5) | 2–4 itens, qualidade melhor (mais raros) |
| **Ornamentado** | chave dourada (dropada por elite ou boss) | garante 1 item **Muito raro** + ouro |

- Abrir o baú usa o **mesmo painel de saque** do corpo (mochila + chão), sem tela nova.
- Baú aberto fica no mapa com a tampa aberta, para saber que já foi visto.
- **Chaves:** item pequeno (1×1) no inventário. A chave de ferro abre qualquer baú ou porta de ferro do **mesmo nível** e some ao descer. Guardas de sala do tesouro carregam a chave.

### Mímico (nível 4+) ✅ implementado
- 5% dos baús de madeira são mímicos.
- Pista: o baú **está um pouco torto** e, de vez em quando, a tampa **treme** quando entra no cone de visão (1 frame de animação).
- Ao apertar E: o baú morde (dano 3–5) e vira inimigo (HP 12, lento, não segue para fora da sala).
- Morto, larga o que um baú de ferro daria. Recompensa por arriscar e por prestar atenção.

---

## 4. Vendedor ✅ implementado

**Problema de hoje:** ele fica no meio do campo de batalha, o que é estranho, e você negocia com goblin olhando.

**Proposta:**
- O vendedor sempre fica numa **sala própria** (Acampamento do vendedor, seção 2), atrás de porta.
- Nível 2 em diante: **60% de chance** de existir um acampamento por nível. Não é garantido, então achar o vendedor vira uma boa surpresa.
- Pista ao ouvir a porta: "Alguém cantarolando."
- Dentro da sala: **zona segura**. Inimigos alertas não entram; quem estava te perseguindo para na porta e espera do lado de fora (ou desiste depois de uns turnos). Isso dá ao jogador um respiro real, e sair da sala vira uma decisão tática.
- Visual: fogueira (luz quente que ilumina a sala toda, sem depender do cone), tapete, mochila de mercadoria.

---

## 5. Boss ✅ implementado

### Quando
- **A cada 5 níveis** (5, 10, 15…) o nível é de boss.
- O nível tem menos inimigos soltos. No fundo do mapa fica uma **porta grande** (2 quadrados de largura, sprite especial) e, atrás dela, a arena.
- **A escada só aparece quando o boss morre** (ou fica dentro da arena, atrás dele).
- Ao ouvir a porta grande, a pista é sempre clara ("O chão treme a cada passo."). Aqui o suspense não é *o que* tem atrás, é *se você está pronto*. Vale achar o vendedor e o santuário antes.

### Mecânicas pensadas para turnos e grade
- **Ataque anunciado:** no turno anterior, o boss marca no chão (quadrados vermelhos pulsando) onde vai bater. A Ilda tem 1 turno para sair. É o centro do combate: posicionamento em vez de trocar dano.
- **Fases:** em 50% do HP o boss muda de comportamento (fala algo, ganha um golpe novo, chama ajuda).
- **Barra de HP do boss** no topo da tela, com o nome.
- **Furtividade limitada:** o boss pode começar dormindo, mas o ataque surpresa nele é no máximo ×2. Senão a adaga ×5 mata o boss num golpe.
- **Recompensa:** baú ornamentado garantido + chave dourada + ouro. O primeiro boss pode dar uma **bolsa maior** ou um **anel único**.

### Bosses propostos (originais)

| Nível | Boss | Bioma | Ideia |
|---|---|---|---|
| 5 | **Chefe Dentuço**, goblin gordo num trono de lixo | Caverna | Não luta corpo a corpo no começo: grita e chama 2 goblins por vez e atira lanças em linha (ataque anunciado em linha reta). Em 50%, desce do trono e investe 3 quadrados em linha reta, anunciado. |
| 10 | **Guardião da Cripta**, esqueleto de armadura completa | Tumba | DEF 3. Golpe giratório que acerta os 8 vizinhos, anunciado com o círculo marcado em volta dele. Em 50%, levanta 3 esqueletos dos sarcófagos da arena. A adaga quase não passa da armadura: pede a espada longa ou o espadão. |
| 15 | **Mãe-Lodo** | Caverna | Lenta. Cada golpe forte nela solta um lodo pequeno. Golpe fraco não divide. Escolha: bater forte e lidar com os filhotes, ou bater fraco e demorar. |

---

## 6. Ordem de implementação recomendada

| # | O quê | Por quê nessa ordem | Estimativa |
|---|---|---|---|
| 1 | **Portas** (fechada bloqueia visão, abrir com barulho) + gerador marcando salas na tumba e na caverna | Base de todo o resto | ~1h |
| 2 | **Sorteio do que tem atrás** + inimigos dormindo + **ouvir à porta** | É o suspense em si | ~45 min |
| 3 | **Baús** (madeira e ferro, chave, arrombar) reusando o painel de saque | Recompensa das salas | ~45 min |
| 4 | **Acampamento do vendedor** (sala segura) | Corrige o vendedor no campo aberto | ~20 min |
| 5 | **Sala secreta** (parede rachada) | Recompensa quem presta atenção | ~30 min |
| 6 | **Santuário, cripta e armadilha** | Variedade | ~40 min |
| 7 | **Mímico** | Tempero depois dos baús | ~20 min |
| 8 | **Primeiro boss** (Chefe Dentuço, nível 5), com ataque anunciado e barra de HP | Exige as peças anteriores (porta grande, arena) | ~1h30 |

---

## Decisões que ficam com você

1. **Vendedor:** 60% de chance por nível, como proposto, ou sempre 1 por nível?
2. **Porta trancada:** só chave + arrombar, ou também uma **gazua** (item consumível, silenciosa, chance de quebrar)?
3. **Boss a cada 5 níveis:** ok, ou prefere mais espaçado (a cada 10)?
4. **Zona segura do vendedor:** inimigos param na porta (proposto) ou entram normalmente?
5. **Mímico:** entra, ou é maldade demais?
