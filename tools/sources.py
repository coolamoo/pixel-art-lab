#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""素材索引查询：画之前先查这里，别凭印象找参考。

用法：
  python3 tools/sources.py 蜗牛            # 按题材/生物名查
  python3 tools/sources.py 水 光影          # 多个词取交集
  python3 tools/sources.py --tag 调色板     # 按标签查
  python3 tools/sources.py --list          # 标签清单
  python3 tools/sources.py --id 12         # 看第 12 条的完整原始记录
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "docs", "sources", "index.json")

# 生物名 → 可能出现的写法，用于把口语查询翻译成索引里的词
ALIAS = {
    "蜗牛": ["蜗牛", "snail", "slug", "蛞蝓"],
    "蛞蝓": ["蛞蝓", "slug", "snail"],
    "蝉": ["蝉", "cicada", "insect", "昆虫", "甲虫", "beetle"],
    "蟹": ["蟹", "crab", "鲎", "甲壳"],
    "龟": ["龟", "turtle", "torpoise"],
    "蛙": ["蛙", "frog", "池塘"],
    "鱼": ["鱼", "fish", "水下"],
    "松鼠": ["松鼠", "squirrel"],
    "鸟": ["鸟", "bird", "水鸟", "鸭", "鹅"],
    "萤火虫": ["萤火", "光点", "发光", "粒子"],
    "水母": ["水母", "jelly"],
    "藤蔓": ["藤蔓", "vine", "攀爬"],
    "竹林": ["竹", "bamboo"],
}


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def show(items, verbose=True):
    for it in items:
        print(f"· {it['name']}  [{it['source']}] {'/'.join(it['tags'])}")
        print(f"  {it['url']}")
        if verbose:
            print(f"  画的是：{it['what']}")
            print(f"  借鉴：{it['take']}")
    print(f"\n共 {len(items)} 条")


def main():
    d = load()
    items = d["items"]
    args = [a for a in sys.argv[1:]]

    if not args or args[0] == "--list":
        for t, names in sorted(d["tags"].items(), key=lambda kv: -len(kv[1])):
            print(f"{t}（{len(names)}）：{'、'.join(names[:6])}{'…' if len(names) > 6 else ''}")
        print(f"\n总 {len(items)} 条")
        return

    if args[0] == "--tag":
        tag = args[1]
        hit = [i for i in items if tag in i["tags"]]
        show(hit)
        return

    if args[0] == "--id":
        i = int(args[1]) - 1
        print(json.dumps(items[i], ensure_ascii=False, indent=2))
        return

    groups = [ALIAS.get(a, [a]) for a in args]     # 每个词一组，组内取或，组间取与
    hit = []
    for it in items:
        blob = it["name"] + "".join(it["tags"]) + it["what"] + it["take"]
        if all(any(w in blob for w in g) for g in groups):
            hit.append(it)
    show(hit)


if __name__ == "__main__":
    main()
