#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_ids.py —— 给《山海经》底表生成稳定主键（拼音 id）

用法:
    python3 docs/shanhai/build_ids.py

输出（都写在 docs/shanhai/data/）:
    beasts_391_v2.json   391 条全量，带 id / id_kind / is_generic / aliases
    beasts_391_v2.csv    同上，id 为第一列
    pool_89_v2.csv       可画池 89 只，加 id 列
    alias.json           别名表

id 规则（2027-01-02 定）:
  1. 已有产品占用的 id 优先（OVERRIDE），永不改动——它是承重墙
  2. 否则用全拼小写连写（ü→v，去声调）
  3. 拼音撞车 → 加卷次后缀：lu 与 鹿 撞车时，鹿 变 lu-dongshan
  4. 转不出拼音（生僻字/名称缺失）→ x-<卷简>-<序号>，id_kind=fallback
  5. 中文名只做显示，不参与引用；编号只做排序
"""
import csv
import json
import os
import re
import sys
from collections import defaultdict

from pypinyin import lazy_pinyin

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")

# 已经落在产品里的 id（gen20v8.py 的键、卡片、已发布内容），不许改
OVERRIDE = {
    "鹿蜀": "lushu", "旋龟": "xuangui", "䍺": "han", "精卫": "jingwei",
    "鯥": "lu", "并封": "bingfeng", "猼訑": "boyi", "毕方": "bifang",
    "穷奇": "qiongqi", "蠪侄": "longzhi", "𪄀𪃑": "yueyan", "乘黄": "chenghuang",
}

VOL_ABBR = {
    "卷一": "nanshan", "卷二": "xishan", "卷三": "beishan", "卷四": "dongshan",
    "卷五": "zhongshan", "卷六": "haiwainan", "卷七": "haiwaixi", "卷八": "haiwaibei",
    "卷九": "haiwaidong", "卷十": "haineinan", "卷十一": "haineixi", "卷十二": "haineibei",
    "卷十三": "haineidong", "卷十四": "dahuangdong", "卷十五": "dahuangnan",
    "卷十六": "dahuangxi", "卷十七": "dahuangbei", "卷十八": "haineijing",
}

# 同物异写（字形异体，不是不同条目）：组内互指
ALIAS_GROUPS = [
    (["驳", "駮"], "字形异体"),
    (["橐驼", "橐駞"], "字形异体"),
    (["旄牛", "牦牛"], "字形异写"),
    (["鵸䳜", "鵸鵌"], "字形异写"),
]

# 注疏/通名类别名：来源要写清，别当成原书正文
ALIAS_NOTED = [
    ("狍鸮", "饕餮", "郭璞注：狍鸮即饕餮"),
    ("帝江", "浑敦", "注疏：帝江一作浑敦/混沌"),
]


def pinyin_of(name):
    if not name:
        return ""
    return "".join(lazy_pinyin(name)).lower().replace("ü", "v")


def vol_abbr(vol):
    for k, v in VOL_ABBR.items():
        if vol.startswith(k):
            return v
    m = re.search(r"卷([一二三四五六七八九十]+)", vol or "")
    return VOL_ABBR.get("卷" + m.group(1), "unknown") if m else "unknown"


def is_generic(row):
    if "泛称" in (row.get("分档") or ""):
        return True
    n = (row.get("名称") or "").strip()
    return n.startswith("多") or n in ("怪兽", "怪蛇", "怪鸟", "怪鱼")


def main():
    src = os.path.join(DATA, "shanhai_391.csv")
    rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    print("读入 %d 条" % len(rows))

    # 第一轮：算基础 id
    base_ids = []
    for i, r in enumerate(rows):
        name = (r.get("名称") or "").strip()
        vol = r.get("卷") or ""
        ab = vol_abbr(vol)
        if name in OVERRIDE:
            bid, kind = OVERRIDE[name], "override"
        else:
            p = pinyin_of(name)
            if p and re.fullmatch(r"[a-z]+", p):
                bid, kind = p, "pinyin"
            else:
                bid, kind = "x-%s-%03d" % (ab, i + 1), "fallback"
        base_ids.append((bid, kind, ab))

    # 第二轮：撞车加卷后缀
    tally = defaultdict(list)
    for i, (bid, _, _) in enumerate(base_ids):
        tally[bid].append(i)
    final = []
    for i, (bid, kind, ab) in enumerate(base_ids):
        if len(tally[bid]) > 1 and kind != "override":
            bid = "%s-%s" % (bid, ab)
            kind = kind + "+vol"
        final.append((bid, kind))

    # 撞车加卷后缀后仍可能重复（同卷同名异写），补序号
    seen = {}
    out_rows = []
    for i, r in enumerate(rows):
        bid, kind = final[i]
        if bid in seen:
            seen[bid] += 1
            bid = "%s-%d" % (bid, seen[bid])
            kind = kind + "+seq"
        else:
            seen[bid] = 1
        name = (r.get("名称") or "").strip()
        out_rows.append({
            "id": bid,
            "cn": name,
            "vol": r.get("卷", ""),
            "vol_abbr": vol_abbr(r.get("卷", "")),
            "place": r.get("地点", ""),
            "quote": r.get("原文", ""),
            "category": r.get("类别", ""),
            "grade": r.get("分档", ""),
            "tags": [t for t in (r.get("标签") or "").split(",") if t],
            "url": r.get("链接", ""),
            "id_kind": kind,
            "is_generic": is_generic(r),
            "aliases": [],
        })

    by_cn = {x["cn"]: x["id"] for x in out_rows if x["cn"]}
    alias = {}

    def add_alias(src_name, dst_name, kind):
        if src_name not in by_cn or dst_name not in by_cn:
            return None
        sid, did = by_cn[src_name], by_cn[dst_name]
        if sid == did:
            return None
        alias.setdefault(sid, [])
        if did not in alias[sid]:
            alias[sid].append(did)
        return (src_name, dst_name)

    for group, kind in ALIAS_GROUPS:
        primary = group[0]
        for other in group[1:]:
            add_alias(other, primary, kind)
    for a, b, note in ALIAS_NOTED:
        add_alias(a, b, note)

    for x in out_rows:
        x["aliases"] = alias.get(x["id"], [])

    # 写文件
    os.makedirs(DATA, exist_ok=True)
    json.dump(out_rows, open(os.path.join(DATA, "beasts_391_v2.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    cols = ["id", "cn", "vol", "vol_abbr", "place", "quote", "category", "grade",
            "tags", "url", "id_kind", "is_generic", "aliases"]
    with open(os.path.join(DATA, "beasts_391_v2.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for x in out_rows:
            y = dict(x)
            y["tags"] = ",".join(x["tags"])
            y["aliases"] = ",".join(x["aliases"])
            w.writerow(y)

    # 可画池
    pool_src = os.path.join(DATA, "pool_89.csv")
    pool = list(csv.DictReader(open(pool_src, encoding="utf-8-sig")))
    miss = []
    pool_out = []
    for r in pool:
        cn = (r.get("名称") or "").strip()
        pid = by_cn.get(cn)
        if not pid:
            miss.append(cn)
        pool_out.append({
            "id": pid or "", "cn": cn, "vol": r.get("卷", ""), "place": r.get("地点", ""),
            "quote": r.get("原文", ""), "category": r.get("类别", ""),
            "score": r.get("评分", ""), "detail": r.get("三项细则", ""),
        })
    with open(os.path.join(DATA, "pool_89_v2.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "cn", "vol", "place", "quote",
                                          "category", "score", "detail"])
        w.writeheader()
        w.writerows(pool_out)

    json.dump({
        "schema": "shanhai-alias/1",
        "updated": "2027-01-02",
        "note": "键是别名条目的 id，值是被指向的正式 id。字形异体与注疏通名分开标注来源。",
        "alias": alias,
        "groups": [{"names": g, "kind": k} for g, k in ALIAS_GROUPS]
                  + [{"names": [a, b], "kind": n} for a, b, n in ALIAS_NOTED],
    }, open(os.path.join(DATA, "alias.json"), "w", encoding="utf-8"),
        ensure_ascii=False, indent=1)

    # 汇报
    kind_cnt = defaultdict(int)
    for x in out_rows:
        kind_cnt[x["id_kind"]] += 1
    print("id 生成方式：%s" % dict(kind_cnt))
    print("泛称条数：%d" % sum(1 for x in out_rows if x["is_generic"]))
    print("别名条目：%d" % len(alias))
    print("可画池 %d 只，未匹配 id：%s" % (len(pool_out), miss or "无"))
    print("产物：beasts_391_v2.json / beasts_391_v2.csv / pool_89_v2.csv / alias.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
