# 醒狮壁纸 · xingshi-bizhi

输入手机型号和一个画面想法，生成适合锁屏或主屏的中文绘图提示词。也可以提供参考图，让助手根据屏幕比例安排主体、时钟留白与裁切空间。

[下载安装包](https://github.com/lioncobra-china/xingshi-bizhi/releases/download/v2.0.0/xingshi-bizhi-v2.0.0.zip) · [使用说明](使用说明.md) · [查看版本](https://github.com/lioncobra-china/xingshi-bizhi/releases)

## 从一句话开始

> 手机壁纸，荣耀 200 Pro 锁屏。雪夜里，一位身穿碧绿长裙的女子举着红灯笼。上方给时间留出深色夜空。只给我提示词。

这款手机的竖屏尺寸为 1224 × 2700。用这句话起稿时，可以把人物和灯笼安排在中下部，避免灯笼的亮光影响时间显示。实际留白可根据真机截图调整。

还可以接着说「保留人物和构图，把雪夜改成雨后的江南小巷」，做一组同主题壁纸。

## 安装到 Codex

1. 在 [Releases](https://github.com/lioncobra-china/xingshi-bizhi/releases) 中下载 `xingshi-bizhi-v2.0.0.zip` 并解压。
2. 将里面的 `xingshi-bizhi` 文件夹放入 Codex 技能目录。默认目录是 `~/.codex/skills/`。如果已设置 `CODEX_HOME`，使用该目录下的 `skills/`。升级前请备份旧版本。
3. 检查文件路径为 `~/.codex/skills/xingshi-bizhi/SKILL.md`。打开新会话，输入「手机壁纸」和你的想法。

本地查询脚本仅依赖 Python 3 标准库。生成图片还需要所用助手具备图像生成功能。没有生图工具时，可以将提示词复制到你使用的绘图工具。

## 离线查询

在项目根目录中运行这些示例。

```bash
python scripts/phone_size.py "荣耀 200 Pro"
python scripts/ratio_check.py --width 1224 --height 2700 --purpose lock
python scripts/gallery_pick.py "水彩|雪夜" --limit 3
```

| 内容 | 数量 | 用途 |
| --- | ---: | --- |
| 机型尺寸 | 1,038 条 | 查找屏幕像素与设备形态 |
| 精选提示词 | 2,846 条 | 按主题查构图、光线与材质 |
| 全量提示词 | 18,598 条 | 扩展检索 |
| 人物设定结构 | 311 条 | 保持系列画面中的人物特征 |
| 手绘风格 | 279 种 | 参照风格、版式和配色预览 |

## 可选的飞书画廊

公开版没有预设飞书文档地址。离线功能无需登录。若要检索自己的文档，可按[飞书配置说明](references/feishu-online-lookup.md)在本机设置环境变量，并给本机的 `lark-cli` 授权。检索会向飞书发送关键词。

## 资料来源

- 手绘风格库源自 [yang0/handraw-style](https://github.com/yang0/handraw-style)，保留[原始许可](assets/handraw-style/LICENSE)与[署名记录](assets/handraw-style/references/attribution.json)。
- 机型尺寸表及其他素材的说明见 [SKILL.md](SKILL.md)。设备的显示缩放、折叠状态和系统裁切可能影响最终效果。
