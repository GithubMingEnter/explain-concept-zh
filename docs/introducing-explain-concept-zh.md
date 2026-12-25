# 我给 Codex 写了个记笔记的 Skill

翻看那篇《边际效应》的笔记时，我最想留下来的是这两行。

```text
增加 0.1，估计多出 0.700，实际算出来是 0.695
增加 1.0，估计多出 7.000，实际算出来是 6.500
```

明明算出来边际效应是 7，怎么多投了一个单位，只多产出 6.5？

以前我问 AI 一个概念，拿到定义，往往还得接着问几轮。这个东西当初是为了解决什么问题？能不能拿个例子算一下？要是我自己写，Python 该怎么写？

后来我把这几句追问写进了 [explain-concept-zh](https://github.com/GithubMingEnter/explain-concept-zh)。现在想记一篇笔记，我在 Codex 里敲一行就行。

```text
$explain-concept-zh 边际效应
```

## 差的那 0.5 去哪儿了？

拿笔记里的例子来说。假设投入是 x，产出是 `10x - 0.5x²`。这是为了方便手算，随手设的一个函数。

投入 3，产出 25.5。平均每份投入换来 8.5 份产出。现在手里又有一份投入，值不值得加进去？光看平均数，我答不上来。

对这个函数求导，得到 `10 - x`。在 3 这个位置，斜率是 7。容易漏掉的是“在 3 这个位置”这几个字。等投入走到 4，斜率已经降到 6 了。

这段路上，斜率从 7 匀速降到 6，平均下来正好是 6.5。要是一路都按起点的 7 算，就多算了 0.5。

我喜欢这个例子还有个原因。想知道步子再小一点会怎么样，改个数就能看。

```python
def output(x):
    return 10 * x - 0.5 * x**2

for step in (1, 0.1, 0.01):
    exact = output(3 + step) - output(3)
    print(f"投入增加 {step}，按起点估算 {7 * step:.5f}，精确增量 {exact:.5f}")
```

步子缩到 0.01，估算值是 0.07000，按原式算是 0.06995。回头再看书上“局部变化率”这几个字，我就知道“局部”指的是哪儿了。

[完整的边际效应笔记](https://github.com/GithubMingEnter/explain-concept-zh/blob/main/examples/marginal-effect.md)里还有个算概率的例子。上面这段为了方便试数字，我稍微改短了些。

## 有一回，我把 PLA 打成了 PLS

当时我想给相机打印个外壳，问的是 `abs and pls 3d print`。Codex 先问我，PLS 是指 PLA 吗？

确实打错了。确认之后，我才接着问哪种适合做外壳、价格差多少，后来又问到了 ASA。

这次我倒挺庆幸它先停了一下。材料名都没对上，后面那张表做得再细，我也不敢照着买。写 Skill 时加的那句“概念存在关键歧义时先澄清”，在这里派上了用场。

我学 [RMSProp](https://github.com/GithubMingEnter/explain-concept-zh/blob/main/examples/rmsprop.md) 的时候，很想看一段能跑的 Python。轮到[打印相机外壳](https://github.com/GithubMingEnter/explain-concept-zh/blob/main/examples/abs-vs-pla.md)，我关心的是孔位合不合、边角会不会翘、用什么办法先试一小块。两篇笔记的“怎么用”，写出来就该长得不一样。

最后固定下来的只有三个问题。**为什么**，原来的办法在哪儿碰了壁？**是什么**，能不能先用一句话讲明白，再拆开讲原理？**怎么用**，我照着做一次，应该看到什么结果？

## 笔记放哪儿

我有时只是随手查个词，有时已经在整理某一章的笔记。前一种情况我懒得想文件名，就让它直接写到 `notes/边际效应.md`。后一种我会把文件名一起给它。

```text
$explain-concept-zh 边际效应 -o "经济学/第 3 章/再多投一单位.md"
```

也可以用平常说话的方式写。

```text
$explain-concept-zh RMSProp，给我一个纯 Python 的例子，保存到 机器学习/优化器/
```

有课件的话，可以让它对着某一份材料讲。这里的文件名换成你自己的就行。

```text
$explain-concept-zh 边际效应 --input "课件/第三讲.md" -o "复习/边际效应.md"
```

想试试的话，在 Linux、macOS 或 WSL 的终端里运行下面三行。

```bash
git clone https://github.com/GithubMingEnter/explain-concept-zh.git
cd explain-concept-zh
bash install.sh
```

脚本会在 `~/.agents/skills/` 里建一个软链接，所以下载下来的目录得留着。装好后，打开自己平常放笔记的项目，在 Codex 里输入前面那行 `$explain-concept-zh 边际效应` 就能试。

如果你也有每次问完 AI 都要补上一句的习惯，可以直接改[这份 SKILL.md](https://github.com/GithubMingEnter/explain-concept-zh/blob/main/skills/explain-concept-zh/SKILL.md)。我自己改得最细的地方，连标题都算上了。最早叫“为什么需要它”，后来我删了“它”，又删了“需要”。翻笔记的时候，看见“为什么”三个字就够了。
