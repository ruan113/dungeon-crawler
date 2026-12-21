# Propostas: o que deixaria o jogo mais divertido

Só propostas, nada implementado. Portas, salas, baús, vendedor e boss estão em [propostas-salas-baus-boss.md](propostas-salas-baus-boss.md). Este arquivo cobre o resto.

Cada ideia diz **por que diverte**, **como encaixa no que já existe** e uma estimativa. No fim há um ranking de diversão por esforço.

---

## 1. Ritmo e tensão

### 1.1 Luz ✅ implementado (versão revisada)
- A visão vem da fonte de luz que a Ilda carrega: **Lanterna** (6, óleo), **Lampião** (8, óleo) ou **Tocha** (5, queima e vira cinza). Sem luz, só 2 quadrados.
- A luz vai na **mão secundária** (disputa com o escudo). Com a **Mochila de viagem**, lanterna e lampião vão no **Gancho** (tocha não).
- **Frasco de óleo** reabastece. **L** cobre/descobre a luz: no escuro, os inimigos só te veem a 3 quadrados.
- **Tochas de parede** iluminam em volta, e o que está iluminado você vê de longe. Dá para pegar a tocha da parede (E): ela vira sua e o lugar fica escuro.

### 1.2 Eventos de nível ✅ implementado
- Com 25% de chance, o nível chega com um modificador anunciado na entrada:
  - "Nível escuro" (visão −2)
  - "Infestação" (o dobro de ratos)
  - "Tesouro esquecido" (ouro em dobro, inimigos +1 HP)
  - "Silêncio mortal" (todo barulho conta em dobro)
  - "Patrulha de esqueletos"
- **Por que diverte:** quebra a repetição sem conteúdo novo pesado.
- ~30 min

---

## 2. Progressão da Ilda

### 2.1 Experiência e talentos: escolha 1 de 3 ✅ implementado
- Matar dá XP. A cada nível de personagem, aparecem **3 talentos sorteados** e você escolhe 1. Exemplos:
  - **Pés leves:** barulho −1
  - **Olho de águia:** +1 alcance com arco
  - **Pele grossa:** +3 HP máx
  - **Carniceira:** saquear um corpo cura 1 HP
  - **Mão rápida:** mexer no inventário não gasta turno 1 vez a cada 3
  - **Lâmina na sombra:** surpresa +1×
- **Por que diverte:** é o maior motor de "só mais uma partida" do gênero. Cada partida monta uma Ilda diferente, e a escolha conversa com o equipamento (build furtiva vs. build tanque).
- Encaixa nos **slots de habilidade 1–4** que já estão na barra: alguns talentos dão habilidade ativa (ex.: "Investida", "Bomba de fumaça").
- ~1h30 (sem as ativas), +30 min por habilidade ativa

### 2.2 Classe no início ✅ implementado
- Tela inicial com 3 escolhas: **Vigia** (a Ilda de hoje: lanterna, equilibrada), **Ladina** (começa com adaga e facas, surpresa melhor, menos HP) e **Mística** (1 magia no slot 1, pouca armadura).
- Cada classe puxa talentos diferentes no sorteio do 2.1.
- ~1h, depois do 2.1

---

## 3. Itens com personalidade

### 3.1 Afixos (prefixo e sufixo) ✅ implementado
- Itens Raros e Muito raros ganham 1–2 afixos sorteados no nome: "Adaga **Venenosa do Falcão**" (veneno 2 turnos + 5% crítico), "Cota **Silenciosa**" (barulho 0), "Elmo **da Coruja**" (+1 visão).
- O tooltip de comparação que já existe mostra a diferença sozinho.
- **Por que diverte:** cada drop vira um bilhete de loteria. Hoje um Espadão Raro é sempre igual a outro Espadão Raro.
- ~1h

### 3.2 Itens únicos ✅ implementado
- Poucos itens nomeados, com efeito que muda o jeito de jogar:
  - **Lâmina Sedenta:** cura 1 por golpe, mas −2 HP máx
  - **Botas do Ladrão de Túmulos:** barulho 0 mesmo de placas, −1 DEF
  - **Lanterna Fria:** luz azul, inimigos não veem o seu cone
  - **Anel do Último Fôlego:** salva da morte 1 vez e quebra
- Aparecem só em baú ornamentado, boss ou sala secreta.
- ~20 min por item

### 3.3 Consumíveis táticos ✅ implementado
- **Bomba** (área 3×3, barulho 6: atrai todo mundo)
- **Frasco de óleo** (arremessa; com fogo vira chão em chamas)
- **Bomba de fumaça** (quebra a linha de visão por 3 turnos: fuga)
- **Pergaminho de mapa** (revela o nível)
- **Pergaminho de retorno** (teleporta para a escada)
- **Por que diverte:** dá ferramentas para sair de situação ruim, e hoje só existe poção.
- Usam a **mesma mecânica de arremesso** das facas: Shift + direção com o item selecionado.
- ~1h para o conjunto

---

## 4. Mapa vivo

### 4.1 Interação com o ambiente ✅ implementado
- **Barril explosivo:** bate ou atira nele → explosão 3×3. Atrair goblins para perto vira tática.
- **Grama alta / teia (caverna):** quem está dentro não é visto de longe. Teia prende 1 turno.
- **Água rasa:** apaga fogo, mas andar nela faz barulho 2.
- **Tochas na parede (tumba):** iluminam a área em volta mesmo fora do cone. Dá para **apagar** (1 turno) e deixar o corredor escuro para os inimigos. A referência que você mandou tem tochas assim.
- **Por que diverte:** o mapa vira arma e esconderijo, não só cenário.
- ~30 min por elemento

### 4.2 Inimigos que pensam um pouco ✅ implementado
- **Goblin covarde:** com pouca vida, foge e grita, chamando quem estiver perto. Perseguir ou deixar ir?
- **Xamã goblin:** fica atrás, cura os outros e foge de você. Prioridade de alvo.
- **Patrulha com rota:** caminho fixo entre salas. Dá para estudar e passar escondido.
- **Inimigos dormindo** (já no doc de salas).
- **Ogro irritável:** se um goblin o acerta sem querer (flecha), ele bate no goblin.
- ~30–45 min cada

---

## 5. Sensação (o "suco") ✅ implementado

Tudo barato, e muda muito como o jogo *parece*:
- **Número de dano flutuando** em cima de quem apanha: branco normal, amarelo crítico, cinza bloqueado por DEF. ~20 min
- **Tremor de tela** em crítico e ao levar golpe forte. ~10 min
- **Animação de ataque:** o sprite avança meio quadrado e volta. ~20 min
- **Sons 8-bit gerados no navegador** (Web Audio, sem arquivo): passo, golpe, flecha, porta, moeda, CLANK do metal. ~45 min
- **Sangue/ossos espalhados** no chão onde algo morreu, que vão ficando. ~15 min

---

## 6. Meta: motivo para jogar de novo ✅ implementado

- **Recordes:** profundidade máxima, ouro, inimigos mortos, com causa da morte ("Morta por um Ogro no nível 6"). ~30 min
- **Masmorra do dia:** mapa com semente igual para todo mundo no mesmo dia; compare o resultado com amigos. ~45 min
- **Herança:** ao morrer, escolha **1 item** para deixar num baú no nível 1 da próxima partida (com qualidade rebaixada um degrau). Uma morte deixa algo. ~40 min
- **Diário da Ilda:** páginas encontradas contam por que a cidade mandou alguém lá embaixo. Coleção que persiste entre partidas. ~1h + texto

---

## 7. Conforto ✅ implementado

- **Clique para andar:** clica num quadrado conhecido e a Ilda vai pelo caminho mais curto, parando se algo aparecer no cone. ~45 min
- **Minimapa** no canto, com o que já foi visto. ~40 min
- **Auto-explorar** (tecla): anda até o canto não visto mais próximo e para em perigo ou item. ~1h

---

## Ranking: diversão por esforço

| # | Proposta | Esforço | Por que primeiro |
|---|---|---|---|
| 1 | **Suco** (dano flutuando, tremor, animação, som) | ~2h | O jogo inteiro fica melhor, sem mudar regra nenhuma |
| 2 | **Talentos 1 de 3** | ~1h30 | Maior motor de replay; usa os slots que já existem |
| 3 | **Óleo da lanterna + apagar** | ~40 min | Tensão e escolha; casa com o lore e com a furtividade |
| 4 | **Afixos** | ~1h | Cada drop vira surpresa |
| 5 | **Consumíveis táticos** | ~1h | Saídas criativas para enrascadas |

Depois: ambiente (barril, tocha), inimigos espertos, recordes/herança, conforto.

Com isto e o doc de salas, a ordem que eu seguiria é: **portas + salas** → **suco** → **talentos** → **baús** → **óleo** → **boss**.
