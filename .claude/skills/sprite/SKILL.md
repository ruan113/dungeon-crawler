---
name: sprite
description: Cria ou redesenha pixel art do dungeon crawler (monstro, herói, NPC, item, prop, terreno). Use sempre que a tarefa for desenhar, melhorar ou corrigir um sprite, mesmo sem o usuário digitar /sprite.
---

# Sprite

Não entregue sprite que você não viu renderizado. Grade de letras parece certa no texto e sai errada na imagem.

## Padrão

Leia `docs/sprites/README.md` antes de tudo: a tabela define a grade de cada categoria e as regras de estilo. Se a categoria não estiver lá, proponha uma linha nova ao usuário antes de desenhar.

Vistas: `d` frente, `u` costas, `r` lado olhando para a direita (o jogo espelha para a esquerda). As três têm a mesma altura, as mesmas cores e o mesmo equipamento. Arma à direita da imagem em `d` aparece à esquerda em `u`. Item e objeto usam só `d`.

## Passos

1. **Abra as referências.** Escolha 2 a 4 pela tabela, gere a folha ampliada e leia a imagem. Listar os nomes não conta como abrir.

   ```bash
   python3 .claude/skills/sprite/preview.py refs <scratchpad>/refs.png docs/referencias/humanoids/soldado-escudo-maca-1.png ...
   ```

   | Vai desenhar | Abra |
   |---|---|
   | Humano, goblin, orc, NPC | `humanoids/` (proporção por grade: `proporcoes-16-20-24-32.png`) e `cenarios/campo-soldados.png` |
   | Aranha, bicho | `monstros/` |
   | Esqueleto, morto-vivo | `cadaveres-ossos/` e `cenarios/caverna-esqueletos.png` |
   | Arma, armadura, escudo, poção | a subpasta do tipo em `itens/` |
   | Móvel, baú, objeto | `props/`, `estruturas/` |
   | Chão, parede, planta | `terreno/`, `vegetacao/` e um de `cenarios/` |
   | Retrato, painel, ícone | `retratos/`, `ui/` |

   Os caminhos partem de `docs/referencias/`. Sem pasta que sirva, use a mais próxima e diga isso na resposta.
2. **Anote 3 observações** das referências que você vai aplicar: proporção, contorno, onde fica a luz.
3. **Escreva `docs/sprites/<tipo>.json`**, na ordem silhueta, volumes, detalhes. Monstro de porte humano não ganha JSON: use `FIG.person` (veja o README). `docs/sprites/goblin.json` é o modelo do formato: `type` é a chave em `TYPES`, `pal` são as letras e cores, `.` é transparente, e `size` (`[largura, altura]`) só entra quando não for 24×24.
4. **Renderize e leia a imagem:**

   ```bash
   python3 .claude/skills/sprite/preview.py docs/sprites/<tipo>.json <scratchpad>/<tipo>.png
   ```

5. **Liste os 3 piores defeitos, corrija e renderize de novo.** Faça no mínimo 3 rodadas. Confira:
   - a silhueta preta sozinha diz o que é?
   - em 50 px ainda dá para ler rosto e arma?
   - há parte cortada na borda, contorno aberto ou pixel solto?
   - as três vistas são o mesmo personagem?
   - ao lado do herói, destoa em tamanho ou densidade?
6. **Mostre antes e depois** ao usuário. Só leve para o `index.html` quando ele aprovar.

## Reprocessar a referência

A referência quase nunca está no estilo do jogo. Ela diz **o que** desenhar; o **como** vem de `docs/sprites/README.md` e dos sprites que já estão no jogo. Antes de desenhar, passe a ideia por esta lista:

| Da referência | No nosso jogo |
|---|---|
| Silhueta, tipo de peça, motivo (asa, presa, runa, chama) | aproveite, com mudança nossa: outra proporção, outra combinação |
| Tamanho e densidade do pixel | 24 px por quadrado; nunca reduza nem amplie a imagem de origem |
| Posição (arma na diagonal) | item de pé, ponta para cima, na grade do item |
| Paleta | rampa de 5 tons do `ramp` e os materiais do jogo (`IRON`, `GOLD`, `WOOD`...), sombra fria e luz quente |
| Contorno colorido, grosso ou ausente | 1 px `#17110f` por fora, posto pelo `obj` |
| Luz de outro lado | de cima, à esquerda |
| Pontilhado, degradê liso, brilho com transparência | manchas chapadas de 2 px ou mais, pixel cheio ou vazio |

Confira no fim: posto ao lado de 3 itens que já estão no jogo, o novo parece feito pela mesma mão? Se parece recortado da folha de referência, refaça.

## Regras

- As referências são material de terceiros: dão a ideia, não o estilo. Não copie pixels, não converta PNG em sprite e não as coloque no jogo.
- Os PNGs estão no `.gitignore`. Se não existirem na máquina, avise e siga só pelo padrão.
