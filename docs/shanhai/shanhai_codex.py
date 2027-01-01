#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""shanhai_codex.py —— 山海经精灵图鉴卡（1080×1920）

精灵来自仓库定稿的 12 只（gen20v8.py），不是临时画的。
版式沿用 codex_v2 的红色图鉴机：上半大屏显示精灵，下半按键排布。

用法：
    python3 shanhai_codex.py             # 12 只全出
    python3 shanhai_codex.py lushu x5    # 指定一只 + 放大倍数
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PAL = "/root/.openclaw/workspace/pal-work/docs/shanhai"
DATA = "/root/.openclaw/workspace/shanhai/beasts_391.json"
sys.path.insert(0, PAL)
sys.path.insert(0, HERE)

import codex_v2 as M          # 图鉴机机身
import gen20v8 as S           # 12 只定稿精灵

CN = {
    "lushu": "鹿蜀", "xuangui": "旋龟", "han": "䍺", "jingwei": "精卫",
    "lu": "鯥", "bingfeng": "并封", "boyi": "猼訑", "bifang": "毕方",
    "qiongqi": "穷奇", "longzhi": "蠪侄", "yueyan": "𪄀𪃑", "chenghuang": "乘黄",
}
ORDER = ["lushu", "xuangui", "han", "jingwei", "lu", "bingfeng",
         "boyi", "bifang", "qiongqi", "longzhi", "yueyan", "chenghuang"]

# 绿屏上写的字。𪄀𪃑 属 CJK 扩展 B，本机字体无字形（会渲染成方块），
# 暂按原文"宵飞而昼伏"取"夜飞"，待字体或名字定了再换。
DISPLAY = {"yueyan": "夜飞"}

FONT = None
for p in ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
          "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"):
    if os.path.exists(p):
        FONT = p
        break


def quotes():
    """从底表取原文。"""
    rows = json.load(open(DATA, encoding="utf-8"))
    by = {}
    for r in rows:
        n = r.get("name")
        if n and n not in by:
            by[n] = r.get("quote", "")
    return by


def pix_text(s, px=8, fg=(60, 60, 66)):
    """先小字再整数放大，保持像素边。"""
    f = ImageFont.truetype(FONT, px) if FONT else ImageFont.load_default()
    w = int(f.getlength(s)) + 2
    im = Image.new("RGB", (max(1, w), px + 4), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.text((1, 0), s, font=f, fill=fg)
    # 白底转透明（贴到纸白上也看不出差别）
    return im.resize((im.width * 3, im.height * 3), Image.NEAREST)


def green_text(s, max_w, base=26, k=4):
    """小绿屏上的字：先小字再整数放大，保持像素边。"""
    f = ImageFont.truetype(FONT, base) if FONT else ImageFont.load_default()
    w = int(f.getlength(s)) + 4
    im = Image.new("RGBA", (max(1, w), base + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((2, 0), s, font=f, fill=(168, 230, 158, 255))
    im = im.crop(im.getbbox() or (0, 0, 1, 1))      # 裁掉字外空白，保证贴上去是正中
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


def card(key, grid, scale=None, q=""):
    frame = M.build().resize((M.GW * M.CELL, M.GH * M.CELL), Image.NEAREST)
    x0, y0, x1, y1 = 18, 40, M.GW - 19, 152       # 纸白显示区（逻辑格）
    sw, sh = (x1 - x0) * M.CELL, (y1 - y0) * M.CELL

    sp = S.render(grid, scale or 30)
    # 按精灵实际像素包围盒居中，而不是按 20×20 空格居中：
    # 旋龟、鯥 这类矮体若按整格居中，会明显偏上/偏下
    bb = sp.getbbox()
    if bb:
        sp = sp.crop(bb)
    frame.paste(sp, (x0 * M.CELL + (sw - sp.width) // 2,
                     y0 * M.CELL + (sh - sp.height) // 2), sp)

    # 名字写进机身左下的小绿屏
    gx0, gy0, gx1, gy1 = M.GREEN_PANEL
    pw, ph = (gx1 - gx0 + 1) * M.CELL, (gy1 - gy0 + 1) * M.CELL
    t = green_text(DISPLAY.get(key, CN[key]), pw)
    frame.paste(t, (gx0 * M.CELL + (pw - t.width) // 2,
                    gy0 * M.CELL + (ph - t.height) // 2), t)
    return frame


def main():
    out = os.path.join(HERE, "shanhai_codex")
    os.makedirs(out, exist_ok=True)
    q = quotes()
    grids = {k: S.outline(g) for k, g, _ in S.ALL}
    want = sys.argv[1:] or ORDER
    for k in want:
        if k not in grids:
            print("没有这只:", k)
            continue
        im = card(k, grids[k], q=q.get(CN[k], ""))
        im.save(os.path.join(out, "codex_%s.png" % k))
        print("出图", k, im.size)


if __name__ == "__main__":
    main()
