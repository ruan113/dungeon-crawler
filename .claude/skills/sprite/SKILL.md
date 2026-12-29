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

## Regras

- As referências são material de terceiros: guiam o estilo. Não copie pixels, não converta PNG em sprite e não as coloque no jogo.
- Os PNGs estão no `.gitignore`. Se não existirem na máquina, avise e siga só pelo padrão.
