#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""壁纸画幅速算（确定性计算，不做主观判断）。

用法示例：
  python ratio_check.py --width 1179 --height 2556
  python ratio_check.py --width 1080 --height 1920 --target 131:284
  python ratio_check.py --width 1080 --height 2400 --purpose home

输出：
  1) 约分比例 + 最接近的常见竖版比例
  2) 三个示意带的像素区间（默认：顶部留白 / 主体带 / 底部通知带；主屏换为图标区）
  3) 给了 --target 时，给出"保高裁宽"和"保宽裁高"两种差值

注意：分带比例是通用起稿默认值，不是任何机型的实测规格，请按真机截图调整。
"""
import argparse
from fractions import Fraction

COMMON = [
    ("9:16", 9, 16),
    ("9:19.5", 9, 19.5),
    ("131:284", 131, 284),
    ("9:20", 9, 20),
    ("9:21", 9, 21),
    ("2:3", 2, 3),
    ("3:4", 3, 4),
]


def nearest_common(w, h):
    r = w / h
    best = None
    for name, a, b in COMMON:
        d = abs(r - a / b)
        if best is None or d < best[0]:
            best = (d, name, a, b)
    return best


def bands(w, h, purpose, top_ratio, bottom_ratio):
    top = round(h * top_ratio)
    bottom_start = round(h * (1 - bottom_ratio))
    if purpose == "home":
        return [
            ("顶部状态区", 0, round(h * 0.06)),
            ("图标区（保持低细节低对比）", round(h * 0.06), round(h * 0.72)),
            ("空位（可放主体）", round(h * 0.72), h),
        ]
    return [
        ("顶部时钟/小组件留白带", 0, top),
        ("主体带（可放主体，仍要避开通知）", top, bottom_start),
        ("底部通知带（少放关键细节）", bottom_start, h),
    ]


def target_diff(w, h, a, b):
    r_src = w / h
    r_tgt = a / b
    lines = []
    # 保高：目标宽 = h * a / b
    tw = h * a / b
    if tw < w:
        cut = w - tw
        lines.append(f"保高裁宽：保留高度 {h}，目标宽约 {tw:.0f}px，左右共裁掉约 {cut:.0f}px（居中每侧约 {cut/2:.0f}px）")
    elif tw > w:
        add = tw - w
        lines.append(f"保高扩宽：保留高度 {h}，目标宽约 {tw:.0f}px，左右需扩出约 {add:.0f}px（居中每侧约 {add/2:.0f}px）")
    else:
        lines.append(f"保高：宽度刚好 {w}px，无需改动")
    # 保宽：目标高 = w * b / a
    th = w * b / a
    if th < h:
        cut = h - th
        lines.append(f"保宽裁高：保留宽度 {w}，目标高约 {th:.0f}px，上下共裁掉约 {cut:.0f}px（居中每侧约 {cut/2:.0f}px）")
    elif th > h:
        add = th - h
        lines.append(f"保宽扩高：保留宽度 {w}，目标高约 {th:.0f}px，上下需扩出约 {add:.0f}px（居中每侧约 {add/2:.0f}px）")
    else:
        lines.append(f"保宽：高度刚好 {h}px，无需改动")
    if abs(r_src - r_tgt) < 1e-6:
        lines.append("原图与目标比例一致，无需裁切或扩图")
    return lines


def parse_ratio(text):
    if ":" in text:
        a, b = text.split(":", 1)
    elif "/" in text:
        a, b = text.split("/", 1)
    else:
        raise SystemExit("--target 需要形如 131:284 或 9:16")
    return float(a), float(b)


def main():
    p = argparse.ArgumentParser(description="壁纸画幅速算")
    p.add_argument("--width", type=int, required=True)
    p.add_argument("--height", type=int, required=True)
    p.add_argument("--purpose", choices=["lock", "home"], default="lock")
    p.add_argument("--target", default="", help="目标比例，如 131:284")
    p.add_argument("--top-ratio", type=float, default=0.18, help="锁屏顶部留白占比（默认 0.18）")
    p.add_argument("--bottom-ratio", type=float, default=0.22, help="锁屏底部通知带占比（默认 0.22）")
    args = p.parse_args()
    w, h = args.width, args.height
    if w <= 0 or h <= 0:
        raise SystemExit("宽高必须为正整数")
    if h <= w:
        print("提示：当前宽 >= 高，不是竖版壁纸方向（壁纸应为竖图）。")

    print(f"输入：{w} × {h} px ｜ 用途：{'主屏' if args.purpose == 'home' else '锁屏'}")
    fr = Fraction(w, h)
    print(f"约分比例：{fr.numerator}:{fr.denominator}")
    d, name, a, b = nearest_common(w, h)
    print(f"最接近的常见竖版比例：{name}（偏差 {d:.4f}）")
    print()
    print("示意带（通用起稿默认，非实测规格）：")
    for label, s, e in bands(w, h, args.purpose, args.top_ratio, args.bottom_ratio):
        print(f"  {label}：y = {s} ~ {e} px")
    if args.target:
        print()
        print(f"目标比例 {args.target}：")
        a, b = parse_ratio(args.target)
        for line in target_diff(w, h, a, b):
            print("  " + line)


if __name__ == "__main__":
    main()
