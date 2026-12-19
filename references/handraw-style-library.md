# 内置 279 画风全库（handraw-style）怎么用

> 位置：`assets/handraw-style/`，上游为 MIT 开源库 **yang0/handraw-style v1.2.15**（本包原样附带，未改）。
> 内容：**279 种画风 + 120 种版式（68 分镜 / 32 信息图 / 20 社媒卡）+ 30 种主题色**，含预览图与提示词原文。

## 一、包里有什么

| 路径 | 内容 |
|---|---|
| `assets/handraw-style/references/styles.json` | 279 种画风：`number` 编号、`group` 分组、`reference` 原作者、`generation_name` 英文风格名、`traits` 中文特征 |
| `assets/handraw-style/STYLES.md` | 279 风格的中文长表（带编号，可读版） |
| `assets/handraw-style/references/layouts.json` + `layouts/` | 120 种版式：JSON 清单 + 每个编号的 `.md` 原文（`SB-` 分镜 68 / `IG-` 信息图 32 / `SC-` 社媒卡 20） |
| `assets/handraw-style/LAYOUTS.md` | 120 版式总表 |
| `assets/handraw-style/references/colors.json` + `COLORS.md` | 30 种主题色：编号 `C-01`…、中英文名、适用气质 |
| `assets/handraw-style/images/individual/001-200/001.webp`、`201-400/…` | 279 风格预览图（文件名=编号） |
| `assets/handraw-style/images/layouts/comic-storyboards/SB-001.webp` 等 | 120 版式预览图 |
| `assets/handraw-style/images/colors/C-01.webp` 等 | 30 主题色预览图 |
| `assets/handraw-style/images/A_*.webp…H_*.webp` | 分组合图（快速总览） |
| `assets/handraw-style/LICENSE`、`references/attribution.json` | MIT 许可证与署名清单（分发时保留） |

## 二、壁纸里怎么用

1. **选画风**：用户说"想要某种感觉"→ 从 `styles.json` 或 `STYLES.md` 按 `group`、`traits` 挑 1 主选 + 1 备选；可先看 `images/individual/` 预览图。
2. **风格标识写法（硬规矩）**：
   ```
   风格：#019 · 原作者 — 英文风格名（Explosive Webcomic Exaggeration）
   ```
   即 `#编号 · 原作者 — 英文生图名` 三者齐全，**英文部分不翻译**（模型靠英文名激活）。中文 `traits` 可写在正文里帮助理解。
3. **配色**：从 `colors.json` 取 1 个主色（写中英文名，如"柿子橙 Persimmon Orange"）；壁纸要低对比，主色占大面积、点缀色 ≤ 2 处。
4. **版式**：壁纸通常是单图，**版式库主要给系列多格/角色卡/主屏信息型参考**；要做"角色设定图"用 `SB-` 分镜里的设定集版式（如 `SB-001` 田字格、`SB-003` 大格带小格），壁纸成品仍按单图 9:16 输出。
5. **编号只许照抄不许编**：每个编号必须在 json 里查得到；用户已指定编号就沿用、不再推荐。

## 三、和壁纸规则拼起来（组合写法）

```text
单张竖版手机锁屏壁纸，铺满整个画布。[主体 + 动作]。[场景/时间]，[低饱和主色] 为主。
[风格：#编号 · 原作者 — 英文风格名]，[材质/笔触词]。柔光从 [方向] 来，只照亮主体。
主体位于画面中部偏下，上方留连续平缓的 [底色] 给系统时钟与小组件，四边留裁切余量。纯底图，无文字、无边框。
```

自检：顶部留白是否平缓（该画风如果纹理很重，顶部就压成同色低对比）；风格标识是否英文齐全；是否只选了一种主画风。

## 四、许可与署名

- 上游：`yang0/handraw-style`（MIT）。本包原样附带 `LICENSE`；对外分享时保留 `LICENSE` 与 `attribution.json`。
- 画风预览图与画风词是社区整理的风格参考，不是本技能原创；回答时不要说成我们自研。
- 不要把预览图当壁纸素材直接分发；它们是风格示例。
