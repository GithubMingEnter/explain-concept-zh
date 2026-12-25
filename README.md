# explain-concept-zh

给 Codex 一个概念，得到一份中文 Markdown 笔记。先交代引入概念的原因，再讲定义和原理，最后用一个例子说明怎么用。

```text
$explain-concept-zh 边际效应
```

默认保存为 `notes/边际效应.md`。可以先看[这份笔记](examples/marginal-effect.md)，里面算了一笔账。边际效应是 7，投入多一个单位，为什么产出只多了 6.5？

## 安装

在 Linux、macOS 或 WSL 中运行以下命令。

```bash
git clone https://github.com/GithubMingEnter/explain-concept-zh.git
cd explain-concept-zh
bash install.sh
```

脚本在 `~/.agents/skills/explain-concept-zh` 创建指向仓库里技能目录的软链接。请保留下载目录。已有同名内容时，脚本会停止，避免覆盖。若 Codex 未发现新技能，可重启后再试。[Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)

也可以用第三方工具 [skills CLI](https://github.com/vercel-labs/skills) 安装。两种方法任选一种。

```bash
npx skills add GithubMingEnter/explain-concept-zh --skill explain-concept-zh --agent codex --global
```

## 在 Codex 中使用

打开存放笔记的项目，在对话里输入下列任意一行。路径相对于当前工作目录，也可以使用绝对路径或 `~/`。

| 请求 | 笔记位置 |
| --- | --- |
| `$explain-concept-zh 边际效应` | `notes/边际效应.md` |
| `$explain-concept-zh 边际效应 -o "经济学/第 3 章.md"` | `经济学/第 3 章.md` |
| `$explain-concept-zh RMSProp 保存到 机器学习/优化器/` | `机器学习/优化器/RMSProp.md` |
| `$explain-concept-zh 边际效应 --input 课件.md --output 复习/边际效应.md` | 参考 `课件.md`，写入 `复习/边际效应.md` |

`--input` 用来指定参考材料。`-o` 和 `--output` 都用来指定保存路径。这些写法供 Codex 理解，直接说“保存到……”也可以。新目录请在末尾加 `/`。省略路径时不会追问，遇到同名文件会另存为 `名称-2.md`、`名称-3.md`。只有明确要求更新已有笔记时才会改原文。

## 笔记示例

- [边际效应](examples/marginal-effect.md)用 Python 对比估算值和精确增量。
- [RMSProp 优化器](examples/rmsprop.md)从手写一次更新讲到调用 PyTorch。纯 Python 示例已运行，PyTorch 示例未运行。
- [ABS 与 PLA](examples/abs-vs-pla.md)以选材和试印为例。试印步骤供读者参考，未做实体打印测试。

遇到会改变答案的歧义，技能会先提问。适合编程的主题会附上代码和预期结果。能否查资料、执行代码或写入文件取决于当前环境。保存失败时，Codex 会说明原因，并在对话中提供完整 Markdown。

技能的主要内容在 [SKILL.md](skills/explain-concept-zh/SKILL.md)。有 Python 3 时可使用随附的[保存脚本](skills/explain-concept-zh/scripts/save_note.py)，也可以直接使用 Codex 的文件工具。

第一次用可以跟着[《我怎样用 Codex 学一个新概念》](docs/introducing-explain-concept-zh.md)写一篇 RMSProp 笔记，再把追问的结果补回原文。欢迎在 [Issues](https://github.com/GithubMingEnter/explain-concept-zh/issues) 里贴出具体的提问和没讲清楚的段落。

## 许可

[MIT](LICENSE) © 2026 GithubMingEnter
