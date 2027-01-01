#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""codex_v2.py —— 按参考图版式重做的竖版图鉴机（1080×1920）

版式来源：用户给的样张。浅色屏幕 + 深色玻璃外框，屏幕在画面上部约六成，
中部红带 + 合页线，下部一排按键，底部铭牌。
135×240 逻辑格，每格 8px。
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

GW, GH = 135, 240
CELL = 8

SHELL = (188, 58, 46)
SHELL_D = (146, 38, 30)
SHELL_L = (212, 82, 66)
SHELL_DD = (116, 28, 22)
INK = (44, 26, 24)
GLASS = (26, 42, 58)
GLASS_L = (40, 60, 80)
BEZ = (246, 246, 240)
BEZ_D = (216, 214, 202)
PAPER = (250, 250, 244)
LENS = (74, 120, 176)
LENS_HI = (150, 190, 226)
BTN_G = (128, 186, 126)
BTN_B = (120, 170, 216)
BTN_W = (245, 245, 236)
BTN_Y = (232, 194, 84)
GREEN_PANEL = (8, 172, 56, 196)   # 小绿屏内区（逻辑格）
RED_DOT = (198, 92, 78)

# 精灵配色（参照样张：蓝灰身体、米白肚皮、浅青信号）
FUR_D = (58, 96, 140)
FUR = (104, 152, 198)
FUR_L = (150, 190, 224)
EAR_IN = (66, 104, 148)
BELLY = (244, 242, 232)
DARK = (22, 26, 34)
WAVE_C = (150, 208, 232)
WAVE_HI = (198, 236, 248)


def spirit(S=96):
    """精灵：96×96 格。"""
    im = Image.new("RGB", (S, S), PAPER)
    d = ImageDraw.Draw(im)
    cx = S / 2

    def E(cx_, cy_, rx, ry, fill):
        d.ellipse((cx_ - rx, cy_ - ry, cx_ + rx, cy_ + ry), fill=fill)

    # 头顶信号：三道细弧 + 顶点珠
    for i, r in enumerate((15, 21, 27)):
        col = WAVE_C if i % 2 == 0 else WAVE_HI
        d.arc((cx - r, 26 - r * 0.78, cx + r, 26 + r * 0.78),
              start=212, end=328, fill=col, width=2)
    E(cx, 30, 3.2, 3.2, WAVE_HI)

    # 耳
    for sx in (-1, 1):
        E(cx + sx * 15, 44, 9.5, 9.0, FUR_D)
        E(cx + sx * 15, 44, 7.0, 6.6, FUR)
        E(cx + sx * 15, 45, 4.4, 4.2, EAR_IN)

    # 身体
    E(cx, 74, 17.5, 14.5, FUR_D)
    E(cx, 73, 15.5, 13.0, FUR)
    # 肚皮
    E(cx, 77, 11.0, 10.0, BELLY)

    # 头
    E(cx, 52, 20.5, 17.5, FUR_D)
    E(cx, 51, 18.8, 16.0, FUR)

    # 眼
    for sx in (-1, 1):
        E(cx + sx * 7.5, 52, 3.6, 4.6, DARK)
        E(cx + sx * 7.5 - 1.2, 50.0, 1.3, 1.4, (252, 252, 250))
    # 鼻
    E(cx, 59.5, 2.0, 1.6, DARK)
    # 嘴（竖线下巴两点）
    d.line((cx, 61.4, cx, 64.0), fill=DARK, width=1)
    E(cx - 2.6, 64.6, 1.0, 0.9, DARK)
    E(cx + 2.6, 64.6, 1.0, 0.9, DARK)

    # 手
    E(cx - 16, 73, 5.4, 5.0, FUR_D)
    E(cx - 16, 72, 4.2, 3.8, FUR)
    E(cx + 16, 73, 5.4, 5.0, FUR_D)
    E(cx + 16, 72, 4.2, 3.8, FUR)

    # 脚
    E(cx - 9, 87, 5.0, 4.0, FUR_D)
    E(cx - 9, 86, 3.8, 3.0, FUR)
    E(cx + 9, 87, 5.0, 4.0, FUR_D)
    E(cx + 9, 86, 3.8, 3.0, FUR)

    # 尾
    for t in range(0, 14):
        a = math.radians(-30 - t * 6.0)
        d.point((cx + 20 + math.cos(a) * 8 * t / 14,
                 80 - math.sin(a) * 3), fill=FUR_D)
    return im


def build():
    im = Image.new("RGB", (GW, GH), SHELL)
    d = ImageDraw.Draw(im)

    # === 机身 ===
    d.rectangle((0, 0, GW - 1, GH - 1), fill=SHELL)
    d.rectangle((0, 0, 2, GH - 1), fill=SHELL_D)          # 左暗边
    d.rectangle((GW - 3, 0, GW - 1, GH - 1), fill=SHELL_D)  # 右暗边
    d.rectangle((0, 0, GW - 1, 22), fill=SHELL_L)          # 顶部亮面
    d.rectangle((0, 0, GW - 1, 3), fill=SHELL_D)
    d.polygon([(GW - 34, GH - 1), (GW - 1, GH - 1), (GW - 1, GH - 46)], fill=SHELL_DD)

    # 左上镜头球
    d.ellipse((7, 7, 25, 25), fill=SHELL_D)
    d.ellipse((8, 8, 24, 24), fill=(206, 212, 222))
    d.ellipse((9, 9, 23, 23), fill=LENS)
    d.ellipse((11, 11, 18, 18), fill=LENS_HI)

    # 右上三灯
    for i, col in enumerate((RED_DOT, BTN_Y, BTN_G)):
        x = 97 + i * 11
        d.ellipse((x, 9, x + 8, 17), fill=INK)
        d.ellipse((x + 1, 10, x + 7, 16), fill=col)

    # === 屏幕：深色玻璃框 + 米白边 + 纸白显示区 ===
    d.rounded_rectangle((7, 27, GW - 8, 164), radius=4, fill=INK)
    d.rounded_rectangle((8, 28, GW - 9, 163), radius=4, fill=GLASS)
    d.rounded_rectangle((10, 30, GW - 11, 161), radius=3, fill=GLASS_L)
    d.rounded_rectangle((11, 31, GW - 12, 160), radius=3, fill=GLASS)
    d.rounded_rectangle((14, 36, GW - 15, 155), radius=2, fill=BEZ)
    d.rounded_rectangle((16, 38, GW - 17, 153), radius=2, fill=BEZ_D)
    d.rectangle((17, 39, GW - 18, 152), fill=PAPER)

    # 屏幕下缘倒影
    d.rectangle((17, 149, GW - 18, 152), fill=(238, 238, 230))

    # 合页线
    d.line((4, 170, GW - 5, 170), fill=SHELL_D)
    d.line((4, 171, GW - 5, 171), fill=SHELL_L)

    # === 按键区 ===
    # 小绿屏：左缘与大屏幕外框对齐（x=8），横向拉长作名字显示
    d.rounded_rectangle((6, 170, 58, 198), radius=3, fill=SHELL_D)
    d.rounded_rectangle((7, 171, 57, 197), radius=2, fill=INK)
    d.rectangle((8, 172, 56, 196), fill=(38, 62, 42))
    d.rectangle((9, 173, 55, 195), fill=(46, 78, 52))
    # 扫描线
    for yy in (179, 185, 191):
        d.line((9, yy, 55, yy), fill=(40, 68, 46))
    # 左上角一点反光
    d.line((10, 175, 18, 175), fill=(74, 118, 80))

    # 十字键
    cx, cy = 71, 184
    d.rectangle((cx - 3, cy - 10, cx + 3, cy + 10), fill=INK)
    d.rectangle((cx - 10, cy - 3, cx + 10, cy + 3), fill=INK)
    d.rectangle((cx - 2, cy - 9, cx + 2, cy + 9), fill=(52, 50, 54))
    d.rectangle((cx - 9, cy - 2, cx + 9, cy + 2), fill=(52, 50, 54))
    d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=(30, 28, 32))

    # 3×3 蓝矩阵
    for r in range(3):
        for c in range(3):
            x0, y0 = 87 + c * 8, 172 + r * 8
            d.rectangle((x0, y0, x0 + 6, y0 + 6), fill=SHELL_D)
            d.rectangle((x0 + 1, y0 + 1, x0 + 5, y0 + 5), fill=BTN_B)

    # 白方块 + 黄点
    d.rounded_rectangle((113, 171, 123, 181), radius=1, fill=SHELL_D)
    d.rounded_rectangle((114, 172, 122, 180), radius=1, fill=BTN_W)
    d.ellipse((115, 187, 123, 195), fill=BTN_Y)

    # === 铭牌 ===
    d.rounded_rectangle((23, 207, GW - 24, 230), radius=4, fill=SHELL_D)
    d.rounded_rectangle((25, 209, GW - 26, 228), radius=4, fill=(190, 92, 74))
    d.rounded_rectangle((34, 216, GW - 35, 220), radius=2, fill=(150, 62, 48))
    for i in range(3):
        d.ellipse((40 + i * 8, 223, 43 + i * 8, 226), fill=(150, 62, 48))
    return im


def compose(sp, out):
    frame = build().resize((GW * CELL, GH * CELL), Image.NEAREST)
    # 纸白显示区（逻辑格）
    x0, y0, x1, y1 = 18, 40, GW - 19, 152
    w, h = (x1 - x0) * CELL, (y1 - y0) * CELL
    # 精灵：整倍放大后放入
    base = sp.width
    scale = max(1, int(min(w, h) * 0.97 / base))
    n = base * scale
    big = sp.resize((n, n), Image.NEAREST)
    frame.paste(big, (x0 * CELL + (w - n) // 2, y0 * CELL + (h - n) // 2))
    frame.save(out)
    return frame


def silhouette(sp):
    """剪影版：非纸白像素一律转实心黑，并膨胀 1 格防断线。"""
    im = sp.copy()
    px = im.load()
    mask = Image.new("L", im.size, 0)
    mp = mask.load()
    for y in range(im.height):
        for x in range(im.width):
            if px[x, y] != PAPER:
                mp[x, y] = 255
    mask = mask.filter(ImageFilter.MaxFilter(3))
    out = Image.new("RGB", im.size, PAPER)
    out.paste(Image.new("RGB", im.size, DARK), (0, 0), mask)
    return out


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    sp = spirit(96)
    sp.save(os.path.join(here, "spirit_v2_96.png"))
    a = compose(sp, os.path.join(here, "v2_color.png"))
    b = compose(silhouette(sp), os.path.join(here, "v2_sil.png"))
    s = Image.new("RGB", (a.width * 2 + 24, a.height), (16, 16, 20))
    s.paste(b, (0, 0)); s.paste(a, (a.width + 24, 0))
    s.thumbnail((1400, 940))
    s.save(os.path.join(here, "v2_compare.png"))
    print("ok", a.size)
