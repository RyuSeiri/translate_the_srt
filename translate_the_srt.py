
import urllib.parse
import urllib.request
import json
import time
import re
import sys
import argparse
from pathlib import Path


GOOGLE_TRANSLATE_URL = (
    "https://translate.googleapis.com/translate_a/single"
)


def translate(text, target="zh-CN", retries=3):
    """使用 Google 免费翻译接口"""

    params = {
        "client": "gtx",
        "sl": "auto",
        "tl": target,
        "dt": "t",
        "q": text
    }

    url = GOOGLE_TRANSLATE_URL + "?" + urllib.parse.urlencode(params)

    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0"
                }
            )

            with urllib.request.urlopen(req, timeout=20) as response:
                result = json.loads(response.read().decode("utf-8"))

            return "".join(
                item[0] for item in result[0] if item[0]
            )

        except Exception as e:
            print(f"翻译失败，重试 {attempt + 1}/{retries}: {e}")
            time.sleep(2 * (attempt + 1))

    return "[翻译失败] " + text


def translate_srt(input_file, output_file, mode="bilingual"):
    content = Path(input_file).read_text(encoding="utf-8-sig")

    # 按字幕块分割
    blocks = re.split(r"\r?\n\s*\r?\n", content.strip())

    output_blocks = []
    total = len(blocks)

    for index, block in enumerate(blocks, 1):
        lines = block.splitlines()

        # 空块或格式不正确的块直接保留
        if len(lines) < 3 or "-->" not in lines[1]:
            output_blocks.append(block)
            continue

        subtitle = "\n".join(lines[2:]).strip()

        if not subtitle:
            output_blocks.append(block)
            continue

        print(f"[{index}/{total}] 正在翻译: {subtitle[:50]}")

        chinese = translate(subtitle)

        if mode == "translated":
            # 只保留翻译后的字幕
            new_block = (
                lines[0] + "\n" +
                lines[1] + "\n" +
                chinese
            )
        else:
            # 原文在上，翻译在下
            new_block = (
                lines[0] + "\n" +
                lines[1] + "\n" +
                subtitle + "\n" +
                chinese
            )

        output_blocks.append(new_block)

        # 避免请求过快
        time.sleep(0.2)

    result = "\n\n".join(output_blocks) + "\n"

    Path(output_file).write_text(
        result,
        encoding="utf-8-sig"
    )

    print("\n翻译完成！")
    print(f"输出文件: {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="翻译 SRT 字幕，可选择保留或移除原文"
    )
    parser.add_argument("input", help="输入的 SRT 文件")

    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "-m", "--mode",
        choices=("bilingual", "translated"),
        default=None,
        help="bilingual：同时保留原文和译文；translated：只保留译文"
    )
    mode_group.add_argument(
        "--bilingual", "--keep-original",
        dest="mode",
        action="store_const",
        const="bilingual",
        help="同时保留原文和译文"
    )
    mode_group.add_argument(
        "--translated-only", "--only-translated",
        dest="mode",
        action="store_const",
        const="translated",
        help="只保留译文，不保留原文"
    )
    parser.add_argument("-o", "--output", help="自定义输出文件路径")

    args = parser.parse_args()
    mode = args.mode or "bilingual"
    input_path = Path(args.input)

    if not input_path.exists():
        print("文件不存在:", input_path)
        sys.exit(1)

    if args.output:
        output_path = Path(args.output)
    else:
        suffix = "translated" if mode == "translated" else "bilingual"
        output_path = input_path.with_name(
            input_path.stem + f".{suffix}.srt"
        )

    translate_srt(input_path, output_path, mode)
