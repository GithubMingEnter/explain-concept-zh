# RMSProp 优化器

> 中文入门笔记。先理解问题，再看公式，最后运行一个小例子。这里讲解不带动量、非中心化、无权重衰减的基础版本。

## 为什么

训练模型需要调整参数，让损失变小。**梯度**描述损失随参数变化的局部趋势；普通梯度下降沿负梯度方向更新参数，**学习率**控制更新的尺度。

困难是：不同参数的梯度大小可能相差很大，而且会随训练变化。统一的学习率可能让某些方向变化过猛，另一些方向推进缓慢。因此，希望能按每个参数近期的梯度尺度分别调整更新。这是 Hinton 讲义讨论的核心问题。[原始讲义，第 27–29 页](https://www.cs.toronto.edu/~hinton/coursera/lecture6/lec6.pdf#page=27)

### 已有方法与动机

原始讲义从 **Rprop** 展开：仅利用梯度正负号的方法，在不同小批次梯度的方向和大小不一致时，会丢失重要的幅度信息。RMSProp 保留当前梯度，同时用近期梯度的尺度进行归一化。[原始讲义，第 28–29 页](https://www.cs.toronto.edu/~hinton/coursera/lecture6/lec6.pdf#page=28)

## 是什么

**RMSProp 是一种为每个参数维护梯度平方的指数移动平均，并用其平方根缩放当前梯度的优化方法。** “指数移动平均”表示越久以前的数据，影响越小。[原始讲义，第 29 页](https://www.cs.toronto.edu/~hinton/coursera/lecture6/lec6.pdf#page=29)

对每个参数分别计算：

$$
v_t=\rho v_{t-1}+(1-\rho)g_t^2
$$

$$
\theta_t=\theta_{t-1}-\eta\frac{g_t}{\sqrt{v_t}+\epsilon}
$$

其中，$g_t$ 是当前梯度，$v_t$ 是梯度平方的移动平均，$\eta$ 是基础学习率，$\rho$ 控制历史信息的保留程度，$\epsilon$ 是防止分母为零的小正数。初始设 $v_0=0$。此处采用 PyTorch 把 $\epsilon$ 加在平方根外的约定。[官方算法说明](https://docs.pytorch.org/docs/2.16/generated/torch.optim.RMSprop.html)

从公式可以看出：在当前梯度相同的条件下，$v_t$ 越大，更新幅度越小。这把“按各参数近期尺度调节更新”的动机落实成了计算规则。注意，这并不意味着只要当前梯度大，实际更新就一定小，因为分子也包含当前梯度。

### 与 AdaGrad 对比

AdaGrad 的逐坐标版本使用历史梯度平方的累积量。下表比较机制，不把它称为 RMSProp 的历史前身。[AdaGrad 原论文，第 3 节](https://jmlr.org/papers/volume12/duchi11a/duchi11a.pdf)

| 比较点 | AdaGrad（逐坐标版本） | RMSProp（基础版本） |
|---|---|---|
| 梯度平方统计 | 累加到当前时刻的梯度平方 | 对梯度平方做指数移动平均 |
| 旧梯度的影响 | 保留在累积和中 | 随时间衰减 |
| 公式带来的区别 | 基础学习率固定时，缩放系数不会随累积和增长而增大 | 统计量可以下降，缩放系数也可以回升 |

AdaGrad 的历史累积有利于利用不同特征的出现频率；若希望缩放更多反映近期梯度，可把 RMSProp 作为比较对象。上面的区别由两种统计方式推得，不是“RMSProp 总会更好”的结论。[AdaGrad 论文](https://jmlr.org/papers/v12/duchi11a.html)、[RMSProp 讲义](https://www.cs.toronto.edu/~hinton/coursera/lecture6/lec6.pdf#page=29)

## 怎么用

适用于能够计算梯度、希望按参数自适应缩放更新的优化问题。是否适合具体训练任务，需要观察实际损失和验证指标；本笔记用单参数问题说明操作过程。

### 示例一：用 Python 实现核心机制

设损失 $L(w)=(w-3)^2$，梯度为 $g=2(w-3)$。我们知道最小值在 $w=3$，因此能直观看出更新有没有朝目标推进。

1. 初始化 $w=0$、$v=0$，设置 $\eta=0.1$、$\rho=0.9$、$\epsilon=10^{-8}$。这些值只用于这个演示。
2. 根据当前位置计算梯度。
3. 更新梯度平方的移动平均。
4. 用缩放后的梯度更新参数，重复并观察损失。

第一步，$g=-6$，$v=0.9\times0+0.1\times36=3.6$，因此 $w\approx0.316228$，开始向 3 移动。

以下代码只需要 Python 3，无需安装深度学习框架：

```python
from math import sqrt

w, v = 0.0, 0.0
lr, rho, eps = 0.1, 0.9, 1e-8

print(f"初始：w={w:.6f}，loss={(w - 3)**2:.6f}")
for step in range(1, 21):
    g = 2 * (w - 3)
    v = rho * v + (1 - rho) * g * g
    w -= lr * g / (sqrt(v) + eps)
    if step in (1, 2, 20):
        print(f"第{step}步：w={w:.6f}，loss={(w - 3)**2:.6f}")
```

实际运行结果：

```text
初始：w=0.000000，loss=9.000000
第1步：w=0.316228，loss=7.202633
第2步：w=0.533179，loss=6.085205
第20步：w=2.267227，loss=0.536957
```

这个例子验证了所写公式和代码的一致性，并展示参数向已知最优点推进；它没有验证 RMSProp 比其他优化器更快。

### 示例二：用 PyTorch 调用现成优化器

依赖：Python 3 和 PyTorch。这个例子继续优化同一个函数，使用自动求导计算梯度，并由优化器维护状态和更新参数。`lr` 对应 $\eta$，`alpha` 对应 $\rho$；显式关闭动量、中心化和权重衰减，使设置与前面的手写版本一致。[PyTorch 接口文档](https://docs.pytorch.org/docs/2.16/generated/torch.optim.RMSprop.html)

```python
import torch

w = torch.tensor(0.0, dtype=torch.float64, requires_grad=True)
optimizer = torch.optim.RMSprop(
    [w], lr=0.1, alpha=0.9, eps=1e-8,
    momentum=0.0, centered=False, weight_decay=0.0,
    foreach=False,
)

for step in range(1, 21):
    optimizer.zero_grad()       # 清除上一步的梯度
    loss = (w - 3).square()     # 计算当前损失
    loss.backward()             # 自动计算梯度
    optimizer.step()           # 更新状态和参数
    if step in (1, 2, 20):
        value = w.detach().item()
        print(f"第{step}步：w={value:.6f}，loss={(value - 3)**2:.6f}")
```

预期第 20 步得到 `w≈2.267227`、`loss≈0.536957`，应与手写版本在舍入精度内一致。这里打印的是更新后的损失。**当前环境未安装 PyTorch，此示例未实际执行；预期值来自前面已运行的基础算法，接口与更新规则已对照官方文档核对。**

## 适用边界与常见误解

- **自适应不等于不用选学习率。** 公式里仍有 $\eta$，演示中的值不能直接当作所有模型的设置。
- **缩放系数不等于最终步长。** 最终更新还要乘当前梯度。
- **这个例子不能证明每次更新都降低损失，也不能证明一般问题一定收敛。** 它只展示了指定函数和参数下的运行结果。
- **实现版本要一致。** 加入动量或使用中心化版本会改变计算；不同框架的 $\epsilon$ 位置也可能不同。[官方实现说明](https://docs.pytorch.org/docs/2.16/generated/torch.optim.RMSprop.html)
