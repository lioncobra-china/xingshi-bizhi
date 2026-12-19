#!/bin/sh
# 醒狮壁纸 · 飞书在线画廊速查（只读，只用不改）
# 用法: sh feishu_lookup.sh <文档键或token> "<关键词1|关键词2>" [输出上限字数，默认4000]
#   文档键: g1 g2 g3 g4 g5 (GPT Image 2 提示词画廊 一~五)
#           g6 (姿势库+服装库)  fax (画风图鉴·壁纸向精选)  birds (鸟类贴纸图鉴)
#           index (AI绘画提示词画廊总目录)
# 输出: 命中片段（已压缩图片说明、截断到上限）；任何失败输出 "SKIP: 原因"，退出码恒为 0
set -u

case "${1:-}" in
  g1) doc="${XINGSHI_FEISHU_G1:-}" ;;
  g2) doc="${XINGSHI_FEISHU_G2:-}" ;;
  g3) doc="${XINGSHI_FEISHU_G3:-}" ;;
  g4) doc="${XINGSHI_FEISHU_G4:-}" ;;
  g5) doc="${XINGSHI_FEISHU_G5:-}" ;;
  g6) doc="${XINGSHI_FEISHU_G6:-}" ;;
  fax) doc="${XINGSHI_FEISHU_FAX:-}" ;;
  birds) doc="${XINGSHI_FEISHU_BIRDS:-}" ;;
  index) doc="${XINGSHI_FEISHU_INDEX:-}" ;;
  "") echo "SKIP: 缺少文档键或token"; exit 0 ;;
  *) doc="$1" ;;
esac
[ -n "$doc" ] || { echo "SKIP: 本机未配置对应的飞书文档"; exit 0; }
kw="${2:-}"
limit="${3:-4000}"
[ -z "$kw" ] && { echo "SKIP: 缺少关键词"; exit 0; }

command -v lark-cli >/dev/null 2>&1 || { echo "SKIP: 本机没有 lark-cli"; exit 0; }
command -v python >/dev/null 2>&1 || { echo "SKIP: 本机没有 python"; exit 0; }

if command -v timeout >/dev/null 2>&1; then
  out="$(timeout 30 lark-cli docs +fetch --doc "$doc" --scope keyword --keyword "$kw" --doc-format markdown 2>/dev/null)"
  rc=$?
else
  out="$(lark-cli docs +fetch --doc "$doc" --scope keyword --keyword "$kw" --doc-format markdown 2>/dev/null)"
  rc=$?
fi
if [ "$rc" -eq 124 ]; then echo "SKIP: 飞书读取超时（30 秒）"; exit 0; fi
if [ "$rc" -ne 0 ] || [ -z "$out" ]; then echo "SKIP: 飞书读取失败（无网络或未授权）"; exit 0; fi

printf '%s' "$out" | python -c '
import json, re, sys
limit = int(sys.argv[1])
raw = sys.stdin.buffer.read().decode("utf-8", "replace")
try:
    d = json.loads(raw)
except Exception:
    print("SKIP: 返回内容不是有效 JSON"); sys.exit(0)
if not d.get("ok"):
    msg = (d.get("error") or {}).get("message", "")
    print("SKIP: 飞书返回错误 " + str(msg)[:80]); sys.exit(0)
c = (d.get("data", {}).get("document", {}) or {}).get("content", "")
if not c.strip():
    print("SKIP: 无命中（可换关键词或换文档）"); sys.exit(0)
c = re.sub(r"<fragment[^>]*>", "", c)
c = re.sub(r"</fragment>", "", c)
c = re.sub(r"!\[[^\]]*\]\([^)]*\)", "[图]", c)
c = re.sub(r"\n{3,}", "\n\n", c).strip()
total = len(c)
if total > limit:
    c = c[:limit] + "\n…（已截断，共 %d 字）" % total
print(c)
' "$limit"
exit 0
