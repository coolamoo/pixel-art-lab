#!/usr/bin/env python3
"""20x20 双帧动画：帧 B = 头整体下移 1 行（呼吸），腿保持。

420 ms/帧循环；两帧都要过连通/站立线/用色/脸留白检查。
"""
import os, importlib.util
from PIL import Image

spec = importlib.util.spec_from_file_location('v8', os.path.join(os.path.dirname(__file__), 'gen20v8.py'))
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)

OUT = os.path.join(os.path.dirname(__file__), 'out20anim')
os.makedirs(OUT, exist_ok=True)
N = 20
HEAD_BOTTOM = 10          # 头占据 y2..10

def frame_b(g):
    """头（含耳角，y<=10）整体下移 1 行，颈/身不动"""
    out = [[None] * N for _ in range(N)]
    for y in range(N):
        for x in range(N):
            c = g[y][x]
            if c is None: continue
            ny = y + 1 if y <= HEAD_BOTTOM else y
            if ny < N: out[ny][x] = c
    return out


def main():
    S = 5
    cols = 4
    rows = (len(V.ALL) + cols - 1) // cols
    sheet = Image.new('RGBA', (cols * (N * S + 10) + 10, rows * (N * S * 2 + 14) + 10), (28, 30, 38, 255))
    bad = []
    for i, (name, raw, eyes) in enumerate(V.ALL):
        a = V.outline(raw)
        b = V.outline(frame_b(raw))
        for tag, g in (('a', a), ('b', b)):
            n, ncol, bottom, conn, px = V.check(g, name)
            fb = V.face_check(g, eyes if tag == 'a' else [(x, y + 1) for (x, y) in eyes])
            if ncol > 5 or not conn or (bottom > 18 and name != 'lu') or fb:
                bad.append((name, tag, ncol, bottom, conn, fb[:2]))
            V.render(g, S).save(os.path.join(OUT, f'{name}_{tag}_x5.png'))
        V.render(a, S).save(os.path.join(OUT, f'{name}_a.png'))
        fa = Image.open(os.path.join(OUT, f'{name}_a_x5.png')).convert('RGBA')
        fb2 = Image.open(os.path.join(OUT, f'{name}_b_x5.png')).convert('RGBA')
        fa.save(os.path.join(OUT, f'{name}.gif'), save_all=True, append_images=[fb2],
                duration=420, loop=0, disposal=2)
        r, c = divmod(i, cols)
        x0 = 10 + c * (N * S + 10)
        y0 = 10 + r * (N * S * 2 + 14)
        sheet.alpha_composite(fa, (x0, y0))
        sheet.alpha_composite(fb2, (x0, y0 + N * S + 4))
    sheet.save(os.path.join(OUT, 'sheet12-ab.png'))
    print('不合格：', bad if bad else '无')
    print('ok', OUT)


if __name__ == '__main__':
    main()
