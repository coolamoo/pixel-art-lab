#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""idcheck.py —— 主键校验（改底表后、加精灵后都跑一次）

用法:
    python3 docs/shanhai/idcheck.py            # 全量校验
    python3 docs/shanhai/idcheck.py lushu      # 按 id 或中文名查一条
    python3 docs/shanhai/idcheck.py 饕餮        # 别名也能查到

校验项:
  1. id 唯一，格式 ^[a-z][a-z0-9-]*$
  2. 12 只已上产品的精灵 id 必须在表内，且与 gen20v8.py 的键一致
  3. 可画池 89 只的 id 必须都能在 391 里找到
  4. 古图 manifest 的 sprites 键必须都能在 391 里找到
  5. 别名指向的 id 必须存在，且不能指向自己
  6. fallback 型 id 单独列出（这些是人看的，别当稳定键用）
"""
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
GEN = os.path.join(BASE, "gen20v8.py")

ID_RE = re.compile(r"^[a-z][a-z0-9-]*$")


def load():
    beasts = json.load(open(os.path.join(DATA, "beasts_391_v2.json"), encoding="utf-8"))
    alias = json.load(open(os.path.join(DATA, "alias.json"), encoding="utf-8"))
    mani = json.load(open(os.path.join(DATA, "reference-manifest.json"), encoding="utf-8"))
    pool = []
    p = os.path.join(DATA, "pool_89_v2.csv")
    if os.path.exists(p):
        import csv
        pool = list(csv.DictReader(open(p, encoding="utf-8-sig")))
    return beasts, alias, mani, pool


def sprite_keys():
    """从 gen20v8.py 里抽 12 只的键（_FNS 那行）。"""
    if not os.path.exists(GEN):
        return []
    s = open(GEN, encoding="utf-8").read()
    m = re.search(r"_FNS\s*=\s*\[(.*?)\]", s, re.S)
    if not m:
        return []
    return re.findall(r"\('([a-z]+)'", m.group(1))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    beasts, alias, mani, pool = load()
    by_id = {b["id"]: b for b in beasts}

    if args:
        q = args[0]
        hit = by_id.get(q) or next((b for b in beasts if b["cn"] == q), None)
        if not hit:
            for src, dsts in (alias.get("alias") or {}).items():
                for d in dsts:
                    if by_id.get(d, {}).get("cn") == q or by_id.get(d, {}).get("aliases") and q in [by_id.get(d, {}).get("cn")]:
                        hit = by_id.get(d)
                        break
                if hit:
                    print("（%s 是 %s 的别名）" % (q, hit["cn"]))
                    break
        if not hit:
            print("查不到 %s" % q)
            return 1
        print("%s  ← id %s" % (hit["cn"], hit["id"]))
        print("  %s / %s / %s / %s" % (hit["vol"], hit["place"], hit["category"], hit["grade"]))
        print("  id_kind=%s  generic=%s  aliases=%s" % (
            hit["id_kind"], hit["is_generic"], hit["aliases"] or "无"))
        print("  原文：%s" % hit["quote"][:80])
        return 0

    errs = []
    ids = {}
    for b in beasts:
        i = b["id"]
        if not ID_RE.fullmatch(i):
            errs.append("id 格式不合法：%s（%s）" % (i, b["cn"]))
        if i in ids:
            errs.append("id 重复：%s（%s / %s）" % (i, ids[i], b["cn"]))
        ids[i] = b["cn"]

    keys = sprite_keys()
    for k in keys:
        if k not in ids:
            errs.append("精灵键 %s 在 391 表里找不到对应 id" % k)

    for r in pool:
        if not r["id"]:
            errs.append("可画池条目缺 id：%s" % r["cn"])
        elif r["id"] not in ids:
            errs.append("可画池 id 不在 391 里：%s（%s）" % (r["id"], r["cn"]))

    for k in (mani.get("sprites") or {}):
        if k not in ids:
            errs.append("古图 manifest 的精灵键不在 391 里：%s" % k)

    al = alias.get("alias") or {}
    for src, dsts in al.items():
        if src not in ids:
            errs.append("别名表键不存在：%s" % src)
        for d in dsts:
            if d not in ids:
                errs.append("别名 %s 指向不存在的 id：%s" % (src, d))
            if d == src:
                errs.append("别名 %s 指向自己" % src)
    for b in beasts:
        for d in b.get("aliases") or []:
            if d not in ids:
                errs.append("条目 %s 的 aliases 指向不存在的 id：%s" % (b["id"], d))

    fb = [b for b in beasts if b["id_kind"] == "fallback"]
    gen = [b for b in beasts if b["is_generic"]]

    print("底表 %d 条，id 唯一 %d 个" % (len(beasts), len(ids)))
    print("精灵键 %d 个：%s" % (len(keys), " ".join(keys) or "(未读到)"))
    print("可画池 %d 只 | 别名 %d 组 | 泛称 %d 条 | fallback %d 条" % (
        len(pool), len(al), len(gen), len(fb)))
    if fb:
        print("\nfallback（名称含生僻字或缺失，id 仅供内部占位）：")
        for b in fb:
            print("  %s  %s  —— %s" % (b["id"], b["cn"] or "(名称缺失)", b["quote"][:36]))
    if errs:
        print("\n不合格 %d 条：" % len(errs))
        for e in errs:
            print("  -", e)
        return 1
    print("\n校验通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
