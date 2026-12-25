# 边际效应（Marginal Effect）

> 这里讨论经济学与统计学中的含义。例子中的函数和数据均为教学设定，不是实际估计结果。

## 为什么

假设你关心投入与产出的关系。知道“投入 3 单位，总产出 25.5 单位”，可以算出平均每单位投入产出 8.5，但仍不能回答：**在现有投入水平上，再增加一点投入，产出会变化多少？**

这是边际分析要解决的问题。总量描述已有规模，边际量描述增量；例如，生产分析中的边际产出关注增加投入带来的额外产出。[OpenStax：短期生产](https://openstax.org/books/principles-economics-3e/pages/7-2-production-in-the-short-run)

统计模型也面临类似问题：简单线性模型的斜率可以直接读出来；加入平方项、交互项，或者预测概率后，某个变量的作用大小往往取决于当前取值。边际效应把模型结果转换成“某个输入变化时，预测结果如何变化”。[Stata 官方手册，第 27–28 页](https://www.stata.com/manuals/rmargins.pdf#page=27)

这是使用动机，而不是关于该概念历史起源的叙述。

## 是什么

**边际效应描述：在其他条件保持不变时，一个输入的变化对应多大的结果变化。** 连续变量通常看局部变化率；类别变量通常比较不同类别下的预测值。[Stata 官方手册，第 30 页](https://www.stata.com/manuals/rmargins.pdf#page=30)

### 连续变量：看当前位置的斜率

设预测结果为 $m(x,z)$，其中 $x$ 是关注的输入，$z$ 代表其他条件：

$$
ME_x(x,z)=\frac{\partial m(x,z)}{\partial x}
$$

符号 $\partial/\partial x$ 表示只改变 $x$，其他输入保持不变。对足够小的变化量：

$$
\Delta m\approx ME_x(x,z)\,\Delta x
$$

边际效应的单位是“结果单位／输入单位”。如果结果是概率，0.02 的概率变化表示 **2 个百分点**。

### 用一个函数看清区别

我们设定一个投入—产出函数，仅在 $0\leq x\leq10$ 内演示：

$$
y=f(x)=10x-0.5x^2,\qquad ME(x)=f'(x)=10-x
$$

在 $x=3$ 时：

| 量 | 计算 | 回答的问题 |
|---|---|---|
| 总产出 | $f(3)=25.5$ | 目前总共多少？ |
| 平均产出 | $f(3)/3=8.5$ | 目前平均每单位投入对应多少产出？ |
| 边际效应 | $f'(3)=7$ | 在当前位置，增加一点投入时，产出的局部变化率是多少？ |

如果增加 $0.1$ 单位投入，近似增加 $7\times0.1=0.7$ 单位产出，精确值是 $f(3.1)-f(3)=0.695$。

如果直接增加整整 $1$ 单位，精确增量是 $f(4)-f(3)=6.5$，不是 7。因为移动过程中斜率也在变化。**导数给出局部变化率，并不总等于增加一个完整单位的精确效果。** 以上数值均由本例函数直接计算。

## 怎么用

### 使用步骤

1. 确定输入、结果和单位，例如“投入量”与“产出量”。
2. 确定要在哪个取值处比较，以及哪些其他条件保持不变。
3. 连续变量求导或近似求导；离散变量直接比较预测值。
4. 报告计算位置、单位和变化量，说明结果来自假设函数还是拟合模型。

当输入只能取 0 或 1 时，通常计算 $m(1,z)-m(0,z)$，而不是假设存在 0.001 这样的取值。[statsmodels 官方说明：dummy 参数](https://www.statsmodels.org/stable/generated/statsmodels.discrete.discrete_model.LogitResults.get_margeff.html)

### 示例一：用 Python 计算局部效应与实际增量

环境：Python 3，无第三方依赖。输入是上面的假设函数和三个投入水平。这里使用中心差分，以当前位置左右两个相近点的变化率近似导数：

$$
f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}
$$

```python
def output(x):
    return 10 * x - 0.5 * x**2


def marginal_effect(fn, x, h=1e-5):
    return (fn(x + h) - fn(x - h)) / (2 * h)


for x in (1.0, 3.0, 7.0):
    me = marginal_effect(output, x)
    print(f"x={x:.0f}，总产出={output(x):.2f}，边际效应={me:.2f}")

x = 3.0
for change in (0.1, 1.0):
    approximation = marginal_effect(output, x) * change
    exact = output(x + change) - output(x)
    print(f"增加{change:.1f}：局部近似={approximation:.3f}，精确增量={exact:.3f}")
```

实测输出：

```text
x=1，总产出=9.50，边际效应=9.00
x=3，总产出=25.50，边际效应=7.00
x=7，总产出=45.50，边际效应=3.00
增加0.1：局部近似=0.700，精确增量=0.695
增加1.0：局部近似=7.000，精确增量=6.500
```

可以看到，在这个例子中总产出仍然增长，边际效应却在下降；两者可以同时发生。

### 示例二：概率模型中的边际效应

假设有一个简单的 Logistic 概率函数：

$$
p(x)=\frac{1}{1+e^{-(-2+0.8x)}}
$$

对这个函数求导得到：

$$
ME(x)=0.8p(x)[1-p(x)]
$$

所以，系数 0.8 不能直接读作“概率增加 0.8”。在 $x=2.5$ 处，概率为 0.5、局部边际效应为 0.2；增加 $0.01$ 单位输入时，预测概率近似增加 0.002，即 0.2 个百分点。这些结论由本例公式推导。

下面仍只使用 Python 标准库。假设三个观测值为 0、2.5、5，计算各点效应及两种汇总：

```python
from math import exp


def probability(x):
    return 1 / (1 + exp(-(-2 + 0.8 * x)))


def marginal_effect(x):
    p = probability(x)
    return 0.8 * p * (1 - p)


observations = (0.0, 2.5, 5.0)
effects = [marginal_effect(x) for x in observations]

for x, effect in zip(observations, effects):
    print(f"x={x:.1f}，预测概率={probability(x):.4f}，边际效应={effect:.4f}")

ame = sum(effects) / len(effects)
mean_x = sum(observations) / len(observations)
mem = marginal_effect(mean_x)
print(f"平均边际效应 AME={ame:.4f}")
print(f"均值处边际效应 MEM={mem:.4f}")
```

实测输出：

```text
x=0.0，预测概率=0.1192，边际效应=0.0840
x=2.5，预测概率=0.5000，边际效应=0.2000
x=5.0，预测概率=0.8808，边际效应=0.0840
平均边际效应 AME=0.1227
均值处边际效应 MEM=0.2000
```

**平均边际效应（AME）**先计算每个观测点的效应，再求平均；**均值处边际效应（MEM）**先把输入取均值，再计算效应。在非线性模型中，两者通常不同。这里的 AME 也不是前面生产例子的“平均产出”。statsmodels 分别用 `at="overall"` 和 `at="mean"` 表达这两种计算方式。[官方接口说明](https://www.statsmodels.org/stable/generated/statsmodels.discrete.discrete_model.LogitResults.get_margeff.html)

## 适用边界与常见误解

- **边际效应不一定递减。** 本文二次函数递减；如果 $f(x)=x^2$，正数区域的边际效应 $2x$ 就递增。
- **要注明计算位置。** 同一模型在不同输入处，边际效应可能不同。
- **模型中的效应不自动等于因果效应。** 对预测函数求导只描述这个函数如何变化；单靠这一步无法证明现实干预的结果。
- **实际估计存在不确定性。** 本文使用已知函数，没有估计误差；从数据拟合模型后，应同时关注标准误或置信区间。相关工具可返回这些统计量。[statsmodels 文档](https://www.statsmodels.org/stable/generated/statsmodels.discrete.discrete_model.LogitResults.get_margeff.html)
- **数值求导有适用条件。** 中心差分适合所考察位置附近光滑且有定义的函数；步长过大可能不够局部，过小可能放大浮点误差。示例中的步长不是通用最优值。
