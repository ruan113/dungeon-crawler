#!/usr/bin/env python3
"""Valida um sprite e gera a folha de conferência, usando chão, herói e sprite() do jogo (index.html não é alterado).

uso: python3 .claude/skills/sprite/preview.py docs/sprites/goblin.json /caminho/saida.png
     python3 .claude/skills/sprite/preview.py refs /caminho/saida.png ref1.png ref2.png ...   (referências ampliadas 4x)
"""
import glob, html as H, json, os, subprocess, sys, tempfile

N = 24  # densidade padrão: pixels por quadrado do mapa
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))


def check(s):
    errs = []
    w, h = s.get('size', [N, N])
    for v in 'dur' if 'u' in s or 'r' in s else 'd':  # item e objeto têm só a vista d
        rows = s.get(v, [])
        if len(rows) != h:
            errs.append(f'{v}: {len(rows)} linhas, esperado {h}')
        for i, r in enumerate(rows):
            if len(r) != w:
                errs.append(f'{v} linha {i}: {len(r)} colunas, esperado {w}')
            bad = set(r) - set(s['pal']) - {'.'}
            if bad:
                errs.append(f'{v} linha {i}: letra fora da paleta {sorted(bad)}')
    return errs


HOOK = r'''
;(() => {
  const s = __SPRITE__, img = ['d', 'u', 'r'].filter(v => s[v]).map(v => sprite(s[v], s.pal)), old = TYPES[s.type]?.imgs, hero = HERO.imgs.d;
  const I = (u, w, x = '') => `<img src="${u}" style="width:${w}px;height:${w}px;object-fit:contain;object-position:bottom;image-rendering:pixelated;${x}">`;
  const strip = z => `<div style="display:flex;margin-bottom:8px">${[hero, old?.d, ...img, img[2]].map((u, i) =>
    `<div class="${TX('cave', 'stone', 0, i, 0)}" style="position:relative;width:${z}px;height:${z}px;background:var(--tx) 0 0/100% 100%;image-rendering:pixelated">${u ? I(u, i < 2 ? z : z * Math.max(s.d.length, s.d[0].length) / __N__, 'position:absolute;bottom:0;left:50%;translate:-50% 0;' + (i === 5 ? 'transform:scaleX(-1)' : '')) : ''}</div>`).join('')}</div>`;
  document.head.querySelectorAll('style:not(:empty)').forEach(s => s.remove()); // os vazios têm as texturas, postas por insertRule
  document.body.innerHTML = `<div style="position:fixed;inset:0;z-index:99999;background:#3a3029;color:#fff;font:14px monospace;padding:12px">
    <div style="display:flex;gap:12px">${img.map(u => I(u, 384, 'background:#57493d')).join('')}</div>
    <p>tamanho real: heroi, atual no jogo, novo frente/costas/direita/esquerda | silhueta | atual ampliado</p>
    <div style="display:flex;gap:24px"><div>${[84, 64, 50].map(strip).join('')}</div>
    <div>${img.map(u => `<span style="display:inline-block;background:#b9a88f;margin-right:6px">${I(u, 120, 'display:block;filter:brightness(0)')}</span>`).join('')}</div>
    ${old ? I(old.d, 216, 'background:#57493d') : ''}</div></div>`;
})();
'''


def main(src, out):
    s = json.load(open(src, encoding='utf-8'))
    errs = check(s)
    if errs:
        sys.exit('\n'.join(errs))
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    head, sep, tail = html.rpartition('}\n</script>')  # fim do bloco do jogo: aqui dentro sprite(), TX e TYPES são visíveis
    if not sep:
        sys.exit('fim do script do index.html não encontrado')
    shot(head + HOOK.replace('__N__', str(N)).replace('__SPRITE__', json.dumps(s)) + sep + tail, out, '1210,700')


def refs(out, files):
    miss = [f for f in files if not os.path.isfile(f)]
    if miss or not files:
        sys.exit(f'referência não encontrada: {miss}')
    imgs = ''.join(f'<img src="file://{H.escape(os.path.abspath(f))}" style="image-rendering:pixelated;zoom:4;margin:2px">' for f in files)
    shot(f'<body style="background:#3a3029">{imgs}', out, '1400,1000')


def shot(page_html, out, size):
    shells = sorted(glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell')))
    if not shells:
        sys.exit('chromium ausente: rode npx playwright install chromium')
    out = os.path.abspath(out)
    if os.path.exists(out):
        os.remove(out)  # imagem velha não pode passar por resultado novo
    with tempfile.TemporaryDirectory() as d:
        page = os.path.join(d, 'p.html')
        with open(page, 'w', encoding='utf-8') as f:
            f.write(page_html)
        r = subprocess.run([shells[-1], '--no-sandbox', f'--user-data-dir={d}/u', f'--screenshot={out}', f'--window-size={size}',
                            'file://' + page], capture_output=True, text=True, timeout=60)
    if not os.path.exists(out):
        sys.exit(r.stderr)
    print('ok', out)


if __name__ == '__main__':
    if len(sys.argv) > 3 and sys.argv[1] == 'refs':
        refs(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) == 3:
        main(*sys.argv[1:])
    else:
        sys.exit(__doc__)
