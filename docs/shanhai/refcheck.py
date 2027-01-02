#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""refcheck.py —— 古图引用清单校验（出片前、提交前跑一次）

用法:
    python3 docs/shanhai/refcheck.py            # 校验
    python3 docs/shanhai/refcheck.py lushu      # 只打印某只精灵参考自哪一幅

规则来源：docs/shanhai/10-reference-policy.md
  1. 古图不进仓库，只留 data/reference-manifest.json
  2. 每条 source 必须有 url / sha1 / 许可 / 核查日期
  3. 每只精灵的 refs.source 必须能在 sources 里找到
  4. refs 目录里不许出现图片/PDF/DJVU
"""
import json
import os
import re
import sys

ROOT = "/root/.openclaw/workspace/pal-work"
MANI = os.path.join(ROOT, "docs/shanhai/data/reference-manifest.json")
REF_DIRS = [os.path.join(ROOT, "refs"), os.path.join(ROOT, "docs/shanhai/refs")]
MEDIA_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".pdf", ".djvu", ".tif", ".tiff")

REQ_SRC = ["id", "edition", "repository", "file", "url", "sha1", "bytes",
           "license", "verified_at", "usable_for"]
STATUS = ("pending", "located", "verified")


def fail(msg, errs):
    errs.append(msg)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if not os.path.exists(MANI):
        print("找不到 %s" % MANI)
        return 1
    d = json.load(open(MANI, encoding="utf-8"))

    if args:
        key = args[0]
        sp = (d.get("sprites") or {}).get(key)
        if not sp:
            print("清单里没有 %s" % key)
            return 1
        print("%s（%s）状态：%s" % (sp.get("cn", key), sp.get("juan", "-"), sp.get("status")))
        for r in sp.get("refs", []):
            src = next((s for s in d["sources"] if s["id"] == r["source"]), {})
            print("  源：%s（%s）" % (src.get("id", r["source"]), src.get("edition", "?")))
            print("  页：%s  裁切：%s" % (r.get("page"), r.get("crop")))
            print("  注：%s" % r.get("note", ""))
        return 0

    errs = []
    if d.get("schema") != "shanhai-reference-manifest/1":
        fail("schema 不是 shanhai-reference-manifest/1", errs)

    ids = set()
    for i, s in enumerate(d.get("sources") or []):
        tag = s.get("id") or "#%d" % i
        for k in REQ_SRC:
            if s.get(k) in (None, "", []):
                fail("source %s 缺字段 %s" % (tag, k), errs)
        if s.get("sha1") and not re.fullmatch(r"[0-9a-f]{40}", str(s["sha1"])):
            fail("source %s 的 sha1 不是 40 位十六进制" % tag, errs)
        if s.get("id") in ids:
            fail("source id 重复：%s" % tag, errs)
        ids.add(s.get("id"))
        if s.get("usable_for") not in ("reference-only", "product"):
            fail("source %s 的 usable_for 取值不合法：%s" % (tag, s.get("usable_for")), errs)

    stat = {k: 0 for k in STATUS}
    for key, sp in (d.get("sprites") or {}).items():
        st = sp.get("status")
        if st not in STATUS:
            fail("精灵 %s 的 status 不合法：%s" % (key, st), errs)
        else:
            stat[st] += 1
        refs = sp.get("refs") or []
        if not refs:
            fail("精灵 %s 没有任何 refs（至少写一条 pending）" % key, errs)
        for r in refs:
            if r.get("source") not in ids:
                fail("精灵 %s 引用了不存在的 source：%s" % (key, r.get("source")), errs)

    for rd in REF_DIRS:
        if not os.path.isdir(rd):
            continue
        for f in os.listdir(rd):
            if f.lower().endswith(MEDIA_EXT):
                fail("refs 目录出现了媒体文件，必须删掉：%s" % os.path.join(rd, f), errs)

    print("manifest: %s" % MANI)
    print("图本源 %d 条，精灵 %d 只（pending %d / located %d / verified %d）" % (
        len(d.get("sources") or []), len(d.get("sprites") or {}),
        stat["pending"], stat["located"], stat["verified"]))
    if errs:
        print("\n不合格 %d 条：" % len(errs))
        for e in errs:
            print("  -", e)
        return 1
    print("校验通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
