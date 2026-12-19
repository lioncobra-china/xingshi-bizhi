#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""醒狮壁纸 · 内置素材库速查

三套素材（都在 assets/，离线可用）：
  curated（默认）  gallery_5m.jsonl             2846 条 / 13 类 / 约 5M 字（精选去重版）
  full             gallery_full.jsonl          18598 条 / 13 类 / 全量原始提示词
  cs               character_sheets.jsonl       311 条 / 人物设定图·三视图·角色卡结构

用法：
  python gallery_pick.py --list                          # 看当前素材的分类与条数
  python gallery_pick.py 水彩|治愈 --limit 3              # 关键词（| 表示或）
  python gallery_pick.py --category 角色设定与三视图 --limit 3
  python gallery_pick.py --category 场景与建筑风景 --random 2
  python gallery_pick.py --source full 像素 --limit 2     # 查全量库
  python gallery_pick.py --source cs --limit 3            # 看人物设定结构
可选：--chars 每条正文显示字数（默认 600）
"""
import argparse, json, os, random, sys
from collections import Counter

SRC = {"curated": "gallery_5m.jsonl", "full": "gallery_full.jsonl", "cs": "character_sheets.jsonl"}


def load(source):
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, "..", "assets", SRC[source])
    if not os.path.exists(p):
        sys.exit("找不到素材文件：" + p)
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("keywords", nargs="*")
    p.add_argument("--source", choices=list(SRC), default="curated")
    p.add_argument("--category", default="")
    p.add_argument("--list", action="store_true")
    p.add_argument("--random", type=int, default=0)
    p.add_argument("--limit", type=int, default=3)
    p.add_argument("--chars", type=int, default=600)
    a = p.parse_args()
    rows = load(a.source)
    if a.list:
        c = Counter(r.get("category", "人物设定结构") for r in rows)
        print(f"[{a.source}] 共 {len(rows)} 条：")
        for k, v in c.most_common():
            print(f"  {k}\t{v}")
        return
    kws = []
    for k in a.keywords:
        kws += [x.strip().lower() for x in k.split("|") if x.strip()]
    hits = [r for r in rows
            if (not a.category or r.get("category", "") == a.category)
            and (not kws or any(k in (r["title"] + " " + r["text"]).lower() for k in kws))]
    if a.random:
        random.shuffle(hits)
        show = hits[: a.random]
    else:
        show = hits[: a.limit]
    print(f"命中 {len(hits)} 条，显示 {len(show)} 条（来源 {a.source}）")
    for r in show:
        body = r["text"].replace("\n", " ")
        if len(body) > a.chars:
            body = body[: a.chars] + "…"
        tag = r.get("category", "人物设定结构")
        print(f"\n[{r['id']}] {tag} ｜ {r['title']} ｜ {len(r['text'])}字")
        print(body)


if __name__ == "__main__":
    main()
