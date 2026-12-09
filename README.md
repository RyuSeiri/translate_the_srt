# SRT 字幕翻译工具

一个使用 Python 编写的 SRT 字幕翻译脚本。脚本通过 Google 免费翻译接口自动识别字幕语言并翻译为简体中文，并支持“保留原文和译文”或“只保留译文”两种模式。

## 环境要求

- Python 3.8 或更高版本
- 可正常访问 Google 翻译接口的网络环境
- 无需安装第三方 Python 包

## 快速开始

进入脚本所在目录：

```powershell
cd "C:\CRTubeGet Downloaded"
```

使用默认双语模式翻译字幕：

```powershell
python translate_the_srt.py "subtitle.srt"
```

## 翻译模式

### 双语模式（默认）

同时保留原文和译文，原文在上，译文在下。

```powershell
python translate_the_srt.py "subtitle.srt" --bilingual
```

也可以使用：

```powershell
python translate_the_srt.py "subtitle.srt" --keep-original
python translate_the_srt.py "subtitle.srt" --mode bilingual
```

默认输出文件名：

```text
subtitle.bilingual.srt
```

### 纯译文模式

只保留翻译后的中文字幕。

```powershell
python translate_the_srt.py "subtitle.srt" --translated-only
```

也可以使用：

```powershell
python translate_the_srt.py "subtitle.srt" --only-translated
python translate_the_srt.py "subtitle.srt" --mode translated
```

默认输出文件名：

```text
subtitle.translated.srt
```

## 自定义输出文件

使用 `-o` 或 `--output` 指定输出路径：

```powershell
python translate_the_srt.py "subtitle.srt" --translated-only -o "中文字幕.srt"
```

双语示例：

```powershell
python translate_the_srt.py "subtitle.srt" --bilingual -o "双语字幕.srt"
```

## 参数说明

| 参数 | 说明 |
| --- | --- |
| `input` | 必需，输入的 SRT 字幕文件路径 |
| `-m`, `--mode` | 选择 `bilingual` 或 `translated` |
| `--bilingual`, `--keep-original` | 同时保留原文和译文 |
| `--translated-only`, `--only-translated` | 只保留译文，不保留原文 |
| `-o`, `--output` | 指定输出文件路径 |
| `-h`, `--help` | 显示帮助信息 |

查看完整命令帮助：

```powershell
python translate_the_srt.py --help
```

## 输出格式

双语模式：

```text
1
00:00:01,000 --> 00:00:03,000
Hello world
你好世界
```

纯译文模式：

```text
1
00:00:01,000 --> 00:00:03,000
你好世界
```

脚本会保留字幕序号和时间轴，输出文件使用 UTF-8 with BOM 编码。

## 注意事项

- 翻译依赖 Google 免费翻译接口，网络不可用或接口受到限制时可能失败。
- 翻译失败时，脚本会显示重试提示；最终失败的内容会保留为 `[翻译失败] 原文`。
- 脚本会保留格式不正确的字幕块，并跳过空字幕。
- 为降低请求过快导致的限制，脚本在每个字幕块翻译后会短暂等待。
