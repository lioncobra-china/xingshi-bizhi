#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""醒狮壁纸 · 内置机型尺寸表速查（assets/phone_sizes.jsonl，1038 条）

用法：
  python scripts/phone_size.py --list                 # 总条数与形态分布
  python scripts/phone_size.py "iPhone 16"           # 关键词模糊查
  python scripts/phone_size.py "Mate XT" --limit 5   # 折叠/三折叠会标出方向提示
  python scripts/phone_size.py "小米 15"

输出每条：型号、长边×短边、形态、竖屏建议（仅直板/小折叠给）与下一步命令提示。
大折叠/三折叠/平板不按竖屏硬算，只给长边×短边并提示确认展开方向。
"""
import argparse, json, os
from collections import Counter

MORPH_ADVICE = {
    "直板": "竖屏：宽={short} 高={long}",
    "小折叠（展开为竖屏）": "竖屏（展开后）：宽={short} 高={long}",
}


def load():
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, "..", "assets", "phone_sizes.jsonl")
    if not os.path.exists(p):
        raise SystemExit("找不到 assets/phone_sizes.jsonl")
    with open(p, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", nargs="*", help="型号关键词，可多个词")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--limit", type=int, default=6)
    a = ap.parse_args()
    rows = load()
    if a.list:
        c = Counter(r["形态"] for r in rows)
        print(f"共 {len(rows)} 条：")
        for k, v in c.most_common():
            print(f"  {k}\t{v}")
        return
    q = " ".join(a.model).strip().lower()
    if not q:
        raise SystemExit("用法：python scripts/phone_size.py \"iPhone 16\"")
    qc = q.replace(" ", "")
    hits = [r for r in rows if qc in (r["型号"] + " " + r["品牌"]).lower().replace(" ", "")]
    # 排序：完全相等 > 前缀 > 包含
    def _rk(r):
        nm = r["型号"].lower().replace(" ", "")
        return (0 if nm == qc else 1 if nm.startswith(qc) else 2, len(nm), -r["长px"], r["型号"])
    hits.sort(key=_rk)
    print(f"关键词「{q}」命中 {len(hits)} 条，显示 {min(a.limit, len(hits))} 条")
    for r in hits[: a.limit]:
        long_px, short_px, morph = r["长px"], r["短px"], r["形态"]
        print(f"\n[{r['品牌']}] {r['型号']}　｜　长边×短边 {long_px}×{short_px}　｜　{morph}")
        if morph in MORPH_ADVICE:
            print("  " + MORPH_ADVICE[morph].format(short=short_px, long=long_px))
            print(f"  下一步（放大看留白/算裁切）：python scripts/ratio_check.py --width {short_px} --height {long_px} --purpose lock")
        else:
            print("  该形态展开后可能是近方形或横屏，不能当竖屏直接裁。")
            print("  先确认用户展开/横置后的实际方向，或让用户截一张图看详情宽高；再决定画幅与留白。")
    print("\n提示：查不到就按常见竖版比例 9:16 起稿并标「待真机确认」；最准是手机截图看详情宽高。")


if __name__ == "__main__":
    main()
