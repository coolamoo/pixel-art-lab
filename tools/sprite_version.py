#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sprite_version.py —— 出片前打一次精灵代码指纹。

用法:
    python3 sprite_version.py

输出:
    gen20v8.py 的 sha256 前 12 位
    该文件在 git 里的最近一次提交（短 hash + 标题）
    12 只足数对照（登记表）
    旧版「三条腿」写法残留检查

为什么要有它：2027-01-02 鹿蜀成片用的是「三条腿」旧版代码，
因为出片在改代码之前、且当时没有任何版本标记，事后只能靠抽帧比对才发现。
此后每次出片留一行指纹，再也不用回头猜。
"""
import hashlib
import os
import re
import subprocess
import sys

PAL = "/root/.openclaw/workspace/pal-work/docs/shanhai"
SRC = os.path.join(PAL, "gen20v8.py")

# 登记表：以 gen20v8.py 2027-01-02 13:46 版为准，改代码时同步改这里
LEGS = [
    ("鹿蜀", 4, "其状如马 → quad_legs(12,14,16,18)"),
    ("旋龟", 4, "其状如龟 → 手写四足 (10,16) 亮 / (12,18) 暗"),
    ("䍺", 4, "其状如羊 → quad_legs"),
    ("精卫", 2, "有鸟焉，赤足 → 手写两足 (13,16)"),
    ("鯥", 4, "其状如牛，陵居，能上岸走 → quad_legs（2027-01-02 补足）"),
    ("并封", 4, "其状如彘 → quad_legs"),
    ("猼訑", 4, "其状如羊 → quad_legs"),
    ("毕方", 1, "一足 → 手写一足 (14)"),
    ("穷奇", 4, "其状如牛 → quad_legs"),
    ("蠪侄", 4, "其状如狐，虎爪 → quad_legs"),
    ("𪄀𪃑", 2, "其状如乌 → bi_legs(13,17)"),
    ("乘黄", 4, "其状如狐 → quad_legs"),
]


def sha12(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def git_last(path):
    repo = "/root/.openclaw/workspace/pal-work"
    try:
        out = subprocess.run(
            ["git", "-C", repo, "log", "-1", "--format=%h %ad %s", "--date=format:%m-%d %H:%M", "--", path],
            capture_output=True, text=True, timeout=20,
        ).stdout.strip()
        return out or "(未提交)"
    except Exception as e:
        return "(git 不可用: %s)" % e


def main():
    if not os.path.exists(SRC):
        print("找不到 %s" % SRC, file=sys.stderr)
        return 1
    text = open(SRC, encoding="utf-8").read()

    print("gen20v8.py  sha256:%s" % sha12(SRC))
    print("最近提交     %s" % git_last(SRC))
    print()

    print("%-6s %-4s %s" % ("精灵", "足数", "依据"))
    for cn, n, why in LEGS:
        print("%-6s %-4s %s" % (cn, n, why))

    print()
    old = re.findall(r"^\s*legs\(g, \([\d, ]+\)", text, re.M)
    if old:
        print("警告：仍有 %d 处旧版三条腿写法 ——" % len(old))
        for line in old:
            print("   ", line.strip())
    else:
        print("旧版三条腿写法：无残留（legs 已全部改为 quad_legs / bi_legs 或手写）")

    return 0


if __name__ == "__main__":
    sys.exit(main())
