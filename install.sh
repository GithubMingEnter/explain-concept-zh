#!/usr/bin/env bash
set -euo pipefail

# 可选参数：安装根目录。默认安装为个人 Codex skill。
repo_dir="$(cd -- "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
skill_source="$repo_dir/skills/explain-concept-zh"
install_root="${1:-$HOME/.agents/skills}"
skill_target="$install_root/explain-concept-zh"

if [[ ! -f "$skill_source/SKILL.md" ]]; then
    printf '找不到技能入口：%s\n' "$skill_source/SKILL.md" >&2
    exit 1
fi

if [[ -e "$skill_target" || -L "$skill_target" ]]; then
    if [[ -L "$skill_target" && "$(readlink "$skill_target")" == "$skill_source" ]]; then
        printf '已经安装：%s\n' "$skill_target"
        exit 0
    fi
    printf '目标已存在，未覆盖：%s\n' "$skill_target" >&2
    exit 1
fi

mkdir -p "$install_root"
ln -s "$skill_source" "$skill_target"
printf '已安装：%s\n请保留源目录：%s\n' "$skill_target" "$skill_source"
