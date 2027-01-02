#!/usr/bin/env python3
"""20x20 v7：先把"脸"撑开，再谈剪影。

v5/v6 的根因：头只有 9 格宽，内部 7 格，双眼占 5 格 → 左右各剩 1 格，看着像贴脸。
v7 把主头改为 **11 宽 × 9 高**（内部 9 格），双眼 2x2、间隔 1、左右各留 **2 格**，
上下分别留 2 / 3 行。头面积 99 px，仍是画面最大色块。

其余沿用 v4：平涂 ≤5 色、4 邻接连通、站立线 y=18。
"""
import os
from PIL import Image

N = 20
OUT = os.path.join(os.path.dirname(__file__), 'out20v8')
os.makedirs(OUT, exist_ok=True)

INK = (18, 22, 34)
W = (238, 230, 212); Ws = (198, 188, 166)
L = (176, 96, 66); Ls = (124, 64, 46); RT = (198, 82, 60)
G = (116, 140, 102); Gs = (74, 92, 66)
BK = (208, 172, 106)
P = (222, 214, 196); Ps = (168, 158, 138); HR = (150, 128, 100)
DB = (92, 76, 66); DBs = (62, 50, 44)
BL = (78, 86, 104); BLs = (52, 58, 74)

HX, HY, HW, HH = 1, 2, 11, 9      # 头 x1..11, y2..10；内部 x2..10 / y3..9；y0..1 留给耳角
EYES = []


def new():
    EYES.clear()
    return [[None] * N for _ in range(N)]


def put(g, x, y, c):
    if 0 <= x < N and 0 <= y < N: g[y][x] = c
def rect(g, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): put(g, x, y, c)
def ell(g, cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0: put(g, x, y, c)


def eye(g, x, y):
    rect(g, x, y, x + 1, y + 1, INK)
    EYES.append((x, y))


def face(g, hx=HX, hy=HY, hw=HW, hh=HH, c=W, shape='rect', eyes=True):
    """实心头：只削四角，内部必须实心；眼在内部居中，左右各 2 格。"""
    rect(g, hx, hy, hx + hw - 1, hy + hh - 1, c)
    if shape == 'round':
        for dx, dy in ((0, 0), (hw - 1, 0), (0, hh - 1), (hw - 1, hh - 1)):
            put(g, hx + dx, hy + dy, None)
        put(g, hx, hy + 1, None); put(g, hx + hw - 1, hy + 1, None)
        put(g, hx, hy + hh - 2, None); put(g, hx + hw - 1, hy + hh - 2, None)
    elif shape == 'flat':
        put(g, hx, hy, None); put(g, hx + hw - 1, hy, None)
        put(g, hx + hw - 1, hy + hh - 1, None)
    elif shape == 'point':                    # 只削右下角，保底宽
        put(g, hx + hw - 1, hy + hh - 1, None)
        put(g, hx + hw - 2, hy + hh - 1, None)
    if eyes:
        eye(g, hx + 3, hy + 4); eye(g, hx + 6, hy + 4)


def eye_single(g, cx, cy):
    rect(g, cx, cy, cx + 1, cy + 1, INK)


def neck(g, c, top=None, bottom=None):
    top = HY + HH - 1 if top is None else top
    bottom = 11 if bottom is None else bottom
    rect(g, HX + HW - 2, top, HX + HW - 1, bottom, c)


def body(g, c, cs, y0=11, y1=14, bx0=12, bx1=18):
    rect(g, bx0, y0, bx1, y1, c)
    rect(g, bx0, y1, bx1, y1, cs)


def legs(g, xs, c, cs, top=15, bottom=17, foot=18):
    for x0 in xs:
        rect(g, x0, top, x0, bottom, c)
        put(g, x0, foot, cs)


def quad_legs(g, xs, c, cs, top=15, bottom=17, foot=18):
    """四足：前后各一对，远侧（第 2、3 条）压暗一档。"""
    for i, x in enumerate(xs):
        near = i in (0, 3)
        rect(g, x, top, x, bottom, c if near else cs)
        put(g, x, foot, cs if near else tuple(max(0, v - 26) for v in cs))


def bi_legs(g, xs, c, cs, top=15, bottom=17, foot=18):
    """两足（鸟）。"""
    for x in xs:
        rect(g, x, top, x, bottom, c)
        put(g, x, foot, cs)


def outline(g):
    out = [r[:] for r in g]
    for y in range(N):
        for x in range(N):
            if g[y][x] is None: continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if not (0 <= nx < N and 0 <= ny < N) or g[ny][nx] is None:
                    out[y][x] = INK; break
    return out


# 1 鹿蜀 马：方头 + 竖耳 + 长吻 + 赤尾 + 四腿
def lushu():
    g = new()
    face(g, c=W)
    rect(g, 8, 0, 9, 2, Ls)                   # 竖耳（深色，3 行）
    rect(g, 11, 2, 11, 5, Ls)                 # 鬃毛
    rect(g, 0, 7, 0, 9, W)                    # 长吻
    neck(g, W)
    body(g, L, Ls); quad_legs(g, (12, 14, 16, 18), L, Ls)
    rect(g, 14, 11, 14, 12, Ls)
    rect(g, 19, 8, 19, 11, RT); put(g, 19, 7, RT)
    return g


# 2 旋龟 龟：扁头压低 + 穹顶甲 + 短腿
def xuangui():
    g = new()
    face(g, hy=HY, hh=9, c=W, shape='flat')
    rect(g, 0, 4, 0, 7, BK)                   # 上喙加长
    neck(g, W, top=8, bottom=11)
    ell(g, 14, 12, 5.0, 3.0, G)               # 甲
    rect(g, 9, 14, 19, 14, Gs)
    for x in (11, 14, 17): put(g, x, 9, Gs)
    put(g, 10, 11, Gs); put(g, 10, 13, Gs)      # 颈褶
    put(g, 14, 15, None)                      # 清掉甲的最底一点，免得被当成第五条腿
    # 四足：近侧两条用亮绿，远侧两条压暗一档（近实远虚）
    for _x, _c, _f in ((10, G, Gs), (12, Gs, (52, 66, 48)),
                       (16, Gs, (52, 66, 48)), (18, G, Gs)):
        rect(g, _x, 15, _x, 17, _c)
        put(g, _x, 18, _f)
    return g


# 3 䍺 羊：低头 + 长角 + 毛尖
def han():
    g = new()
    face(g, hy=HY, hh=9, c=P, shape='round')
    rect(g, 2, 0, 3, 4, HR); rect(g, 7, 0, 8, 4, HR)     # 长角（5 行）
    neck(g, P, top=8, bottom=11)
    body(g, P, Ps)
    for x in (13, 15, 17): put(g, x, 10, P)
    quad_legs(g, (12, 14, 16, 18), P, Ps)
    return g


# 4 精卫 鸟：尖头 + 尖喙 + 冠羽 + 翘尾 + 双腿
def jingwei():
    g = new()
    face(g, c=W, shape='point')
    rect(g, 0, 5, 0, 6, BK)                   # 尖喙
    rect(g, 5, 0, 6, 2, RT)                   # 冠羽（赤色，3 行）
    neck(g, Ws)
    ell(g, 14, 12, 3.2, 2.2, Ws)              # 身
    rect(g, 15, 10, 19, 10, W)                # 翘尾（接住身背）
    rect(g, 13, 14, 13, 17, Ws); put(g, 13, 18, Ws)
    rect(g, 16, 14, 16, 17, Ws); put(g, 16, 18, Ws)
    return g


# 5 鯥 鱼：圆头 + 鱼嘴 + 背鳍 + 蛇尾 + 四足（其状如牛，陵居，能上岸走）
def lu():
    g = new()
    C1, C2, C3 = (96, 140, 158), (62, 100, 116), (150, 186, 196)
    face(g, c=C1, shape='round')
    rect(g, 0, 4, 0, 8, C2)                   # 鱼嘴加长
    rect(g, 2, 8, 2, 10, C2)                  # 鳃线
    neck(g, C1)
    ell(g, 14, 12, 4.4, 2.4, C1)              # 身
    rect(g, 12, 9, 16, 10, C3)                # 背鳍
    rect(g, 17, 13, 18, 13, C2); put(g, 19, 12, C2)   # 蛇尾
    rect(g, 12, 14, 18, 14, C2)               # 腹底横条（四足都要接上）
    quad_legs(g, (12, 14, 16, 18), C1, C2)    # 其状如牛：四足
    return g


# 6 并封 双头彘：方头 + 后首（单眼）
def bingfeng():
    g = new()
    face(g, c=DB)
    rect(g, 2, 0, 3, 2, DBs); rect(g, 7, 0, 8, 2, DBs)   # 短耳（3 行）
    put(g, 1, 8, (232, 226, 210)); put(g, 1, 9, (232, 226, 210))  # 獠牙
    neck(g, DB)
    body(g, DB, DBs)
    rect(g, 14, 5, 19, 10, DB)                # 后首
    eye_single(g, 16, 7)
    quad_legs(g, (12, 14, 16, 18), DB, DBs)
    return g


# 7 猼訑 九尾羊：扁头 + 四耳 + 低身 + 尾扇
def boyi():
    g = new()
    Y1, Y2 = (230, 208, 158), (176, 154, 110)
    face(g, hy=HY, hh=9, c=Y1, shape='flat')
    rect(g, 2, 0, 3, 2, Y2); rect(g, 7, 0, 8, 2, Y2)      # 上耳（深色 3 行）
    rect(g, 0, 4, 0, 5, Y1); rect(g, 0, 7, 0, 8, Y1)      # 侧耳
    neck(g, Y1, top=8, bottom=11)
    body(g, Y1, Y2)
    rect(g, 19, 9, 19, 13, Y2); put(g, 18, 10, Y2)        # 尾扇
    quad_legs(g, (12, 14, 16, 18), Y1, Y2)
    return g


# 8 毕方 一足鸟：尖头 + 顶火 + 单足
def bifang():
    g = new()
    face(g, c=RT, shape='point')
    rect(g, 0, 5, 0, 6, BK)                   # 喙
    rect(g, 8, 0, 9, 2, BK)                   # 顶火（3 行）
    neck(g, RT)
    body(g, RT, (150, 52, 40), y1=12)
    rect(g, 14, 13, 14, 17, RT); put(g, 14, 18, (150, 52, 40))   # 一足
    return g


# 9 穷奇 蝟毛牛：方头 + 双角 + 背脊锯齿
def qiongqi():
    g = new()
    Q1, Q2 = (128, 118, 110), (86, 78, 72)
    face(g, c=Q1)
    # 双角删掉：docs/sprite-states.md 规定双角独占给䍺。
    # 穷奇按「其状如牛，蝟毛」走背脊锯齿，形状差异从 6 格拉到 30 格以上。
    neck(g, Q1)
    body(g, Q1, Q2)
    for x in (12, 14, 16, 18):
        put(g, x, 9, HR); put(g, x, 10, Q2)            # 蝟毛：背脊两排尖刺
    put(g, 11, 11, Q2); put(g, 19, 11, Q2)
    quad_legs(g, (12, 14, 16, 18), Q1, Q2)
    return g


# 10 蠪侄 多首狐：尖头 + 第二头（单眼）+ 多尾 + 虎爪
def longzhi():
    g = new()
    O1, O2 = (200, 148, 74), (150, 106, 48)
    face(g, hy=HY, hh=9, c=O1, shape='point')
    rect(g, 2, 0, 3, 2, O2); rect(g, 7, 0, 8, 2, O2)      # 狐耳（3 行）
    neck(g, O1, top=8, bottom=11)
    body(g, O1, O2)
    rect(g, 15, 5, 19, 8, O1); eye_single(g, 17, 6)       # 第二头
    rect(g, 19, 9, 19, 12, O2)                            # 多尾
    quad_legs(g, (12, 14, 16, 18), O1, O2)
    put(g, 13, 14, (232, 226, 210)); put(g, 17, 14, (232, 226, 210))
    return g


# 11 𪄀𪃑 夜行乌：圆头 + 面盘 + 双翼高展
def yueyan():
    g = new()
    face(g, c=BL, shape='round')
    rect(g, 3, 4, 4, 6, BLs)                  # 面盘
    rect(g, 2, 0, 3, 2, BLs); rect(g, 7, 0, 8, 2, BLs)    # 耳簇（3 行）
    neck(g, BL)
    body(g, BL, BLs)
    rect(g, 16, 4, 18, 7, BL); rect(g, 18, 8, 19, 10, BL)  # 双翼
    rect(g, 17, 10, 18, 11, BL)                            # 翼根接身
    bi_legs(g, (13, 17), BL, BLs)                          # 鸟，两足
    return g


# 12 乘黄 长吻狐：尖头 + 长吻 + 背角 + 长尾
def chenghuang():
    g = new()
    A1, A2 = BK, (150, 118, 62)
    face(g, c=A1, shape='point')
    rect(g, 0, 7, 0, 9, (232, 202, 148))      # 长吻
    rect(g, 2, 0, 3, 2, A2); rect(g, 7, 0, 8, 2, A2)      # 狐耳（3 行，深色）
    neck(g, A1)
    body(g, A1, A2)
    rect(g, 14, 9, 15, 10, HR)                # 背角
    rect(g, 19, 8, 19, 11, A2); put(g, 18, 9, A2)
    quad_legs(g, (12, 14, 16, 18), A1, A2)
    return g


_FNS = [('lushu', lushu), ('xuangui', xuangui), ('han', han),
        ('jingwei', jingwei), ('lu', lu), ('bingfeng', bingfeng),
        ('boyi', boyi), ('bifang', bifang), ('qiongqi', qiongqi),
        ('longzhi', longzhi), ('yueyan', yueyan), ('chenghuang', chenghuang)]

ALL = []
for _n, _f in _FNS:
    _g = _f()
    ALL.append((_n, _g, EYES[:]))


def render(g, scale=1):
    img = Image.new('RGBA', (N, N), (0, 0, 0, 0)); px = img.load()
    for y in range(N):
        for x in range(N):
            c = g[y][x]
            if c: px[x, y] = (c[0], c[1], c[2], 255)
    return img.resize((N * scale, N * scale), Image.NEAREST) if scale > 1 else img


def face_check(g, eyes, pad=2):
    """眼对留白：左眼左侧、右眼右侧各 pad 格必须是头面；两眼上下各 pad 行同理"""
    if len(eyes) < 2: return []
    (lx, ly), (rx, ry) = eyes[0], eyes[1]
    bad = []
    for k in range(1, pad + 1):
        for (nx, ny) in [(lx - k, ly), (lx - k, ly + 1),
                         (rx + 1 + k, ry), (rx + 1 + k, ry + 1),
                         (lx, ly - k), (lx + 1, ly - k), (rx, ry - k), (rx + 1, ry - k),
                         (lx, ly + 1 + k), (lx + 1, ly + 1 + k), (rx, ry + 1 + k), (rx + 1, ry + 1 + k)]:
            if not (0 <= nx < N and 0 <= ny < N) or g[ny][nx] in (None, INK):
                bad.append(((lx, ly), (nx, ny)))
    return bad


def check(g, name):
    pts = {(x, y) for y in range(N) for x in range(N) if g[y][x]}
    seen = set(); stack = [next(iter(pts))]
    while stack:
        x, y = stack.pop()
        if (x, y) in seen: continue
        seen.add((x, y))
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n in pts and n not in seen: stack.append(n)
    cols = {g[y][x] for (x, y) in pts}
    bottom = max(y for (x, y) in pts)
    return name, len(cols), bottom, len(seen) == len(pts), len(pts)


def main():
    S = 5
    cols = 4
    rows = (len(ALL) + cols - 1) // cols
    sheet = Image.new('RGBA', (cols * (N * S + 10) + 10, rows * (N * S + 10) + 10), (28, 30, 38, 255))
    bad = []
    for i, (name, raw, eyes) in enumerate(ALL):
        g = outline(raw)
        n, ncol, bottom, conn, px = check(g, name)
        fb = face_check(g, eyes)
        if ncol > 5 or not conn or (bottom > 18 and name != 'lu') or fb:
            bad.append((n, ncol, bottom, conn, fb[:3]))
        render(g).save(os.path.join(OUT, f'{name}.png'))
        render(g, S).save(os.path.join(OUT, f'{name}_x5.png'))
        r, c = divmod(i, cols)
        sheet.alpha_composite(render(g, S), (10 + c * (N * S + 10), 10 + r * (N * S + 10)))
        print(f'{n}: 色 {ncol}, 底 {bottom}, 连通 {conn}, 脸留白 {"2格OK" if not fb else fb[:2]}')
    sheet.save(os.path.join(OUT, 'sheet12.png'))
    print('不合格：', bad if bad else '无')
    print('ok', OUT)


if __name__ == '__main__':
    main()
