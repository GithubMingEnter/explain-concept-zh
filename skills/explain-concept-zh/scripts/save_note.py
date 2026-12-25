"""Save a new UTF-8 Markdown note from stdin without replacing existing notes."""

import argparse
import os
from pathlib import Path
import re
import sys
from itertools import count


def destination(concept, output):
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "-", concept).strip(" .")
    if not name:
        raise ValueError("请提供有效的概念名称")
    if output is None:
        return Path("notes") / (name + ".md")
    if not output.strip():
        raise ValueError("输出路径为空，请省略 -o 或指定路径")
    path = Path(output).expanduser()
    if path.is_dir() or output.endswith(("/", os.sep)):
        return path / (name + ".md")
    return path if path.suffix else path.with_suffix(".md")


def save(path, markdown):
    if not markdown.strip():
        raise ValueError("笔记内容为空")
    path.parent.mkdir(parents=True, exist_ok=True)
    for index in count(1):
        target = path if index == 1 else path.with_name(
            f"{path.stem}-{index}{path.suffix}"
        )
        try:
            with target.open("x", encoding="utf-8") as stream:
                stream.write(markdown)
            return target.absolute()
        except FileExistsError:
            continue


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("concept")
    parser.add_argument("-o", "--output")
    args = parser.parse_args()
    try:
        path = destination(args.concept, args.output)
        print(save(path, sys.stdin.buffer.read().decode("utf-8")))
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
