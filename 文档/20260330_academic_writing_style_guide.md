# 顶刊论文学术写作风格分析指南

> 基于 Nature、PNAS、Nature Communications、Science、AER、JPE、AJAE 等期刊共 12+ 篇高引文章的系统分析
> 分析时间：2026-03-30

---

## 一、文章整体结构逻辑

### 1.1 经济学类期刊（AER / JPE / AJAE）

标准结构：
```
I. Introduction（最重要，通常占全文10-15%篇幅）
II. Background / Institutional Setting（交代政策、制度背景）
III. Data（数据来源、处理方式）
IV. Empirical Strategy（识别策略、计量方法）
V. Results（主要回归表格与分析）
VI. Robustness / Heterogeneity（稳健性、异质性分析）
VII. Conclusion
References
Appendix / Online Appendix（详尽方法与辅助图表）
```

**关键逻辑链**：识别的因果问题 → 利用外生变动或自然实验 → 主要结果 → 异质性与机制 → 政策含义

### 1.2 自然科学类期刊（Nature / PNAS / Nature Comm.）

标准结构：
```
Abstract（150-300字，单段）
Introduction（交代背景、研究缺口、本文贡献）
Results（按逻辑顺序呈现，各小节有副标题）
Discussion（解读意义、局限性、未来方向）
Methods（通常详细，有时移至文末或SI）
References
Supplementary Information
```

**关键逻辑链**：全球/社会问题 → 已知/未知 → 本文如何填补 → 核心发现 → 政策/科学意义

---

## 二、Introduction 写法（五段式黄金结构）

所有期刊的 Introduction 都遵循基本相同的逻辑层次，可归纳为"倒漏斗"结构：

### 段落结构模板

**第1段：宏观重要性（Why this matters）**
> 从全球性/社会性问题起笔，建立研究的重要性。
> 
> 示例（Lark et al. 2022, PNAS）：
> *"Bioenergy is an essential component of most proposed pathways to reduce anthropogenic greenhouse gas (GHG) emissions and limit global warming to 1.5 or 2 °C..."*
>
> 示例（Hultgren et al. 2025, Nature）：
> *"Disruptions of the global food system owing to climate change threaten human well-being and social stability..."*

**第2段：文献综述与研究缺口（What is known / unknown）**
> 简要回顾已有研究，精准指向知识空白。关键词：**"however"、"yet"、"remains unclear"、"limited"**
>
> 示例（Mérel & Gammans 2021, AJAE）：
> *"Despite its growing popularity, the panel method has been criticized for its purported inability to account for long-run adaptation..."*
>
> 示例（Zheng et al. 2023, Nature Comm.）：
> *"It remains unclear regarding how recultivating and reforesting global abandoned cropland can support food production... Assessments of trade-offs and synergies across different purposes of using abandoned cropland are also generally lacking."*

**第3段：本文研究方法（What we do）**
> 简洁说明数据、方法、研究框架。动词通常是 **"we develop / we estimate / we combine / we integrate"**
>
> 示例（Lark et al. 2022）：
> *"Here we combine econometric analyses, land use observations, and biophysical models to estimate the realized effects of the RFS..."*

**第4段：主要结论（What we find）**
> 直接点出核心定量结论，通常配合具体数字。
>
> 示例（Lark et al. 2020, Nature Comm.）：
> *"We find that croplands have expanded at a rate of over one million acres per year, and that 69.5% of new cropland areas produced yields below the national average..."*

**第5段：政策含义与贡献总结（Why it matters / What we contribute）**
> 收尾，回应第1段的重要性，总结贡献。

---

## 三、Results 写法规范

### 3.1 论点驱动，非数据罗列

✅ 正确做法：每个段落/小节用一句概括性论断（topic sentence）开头，数据证明论断。

> "We found that the RFS stimulated 20.8 billion L of additional annual ethanol production... This heightened demand led to persistent increases in corn prices of ∼31%..."

❌ 错误做法：直接上数字，没有论断句。

### 3.2 数字报告规范

- 始终报告**置信区间或标准差**：`31% (95% CI: 5%, 70%)`
- 大数字用英文简写：`2.8 Mha`、`397.7 Tg CO2e`
- 括号内补充参考：`(Fig. 1)、(Table 1)、(SI Appendix, Table S1)`
- 精确性与可读性兼顾：首次出现极精确数字，后续用约数

### 3.3 Results 副标题写法

- 经济学期刊：通常无副标题，按自然段落推进
- 自然科学期刊：用名词短语或完整句描述每节内容

| 期刊 | 副标题风格 | 示例 |
|------|-----------|------|
| Nature / PNAS | 名词短语 | "Food production and climate change mitigation potential" |
| Nature Comm. | 名词短语 | "Global abandoned cropland"; "Trade-offs and synergies" |
| Science | 简洁名词 | "Climate Impacts on Yield" |

---

## 四、Discussion / Conclusion 写法

### 4.1 Discussion 逻辑层次（自然科学类）

1. **重申核心发现**（不能只是 repeat results，要升华解读）
2. **对比前人文献**：与已有研究的异同，解释差异原因
3. **机制解释**：为什么会有这个结果
4. **研究局限性**：主动坦诚局限，但用"框架"而非"道歉"语气
5. **政策/实践意义**：与全球目标（SDGs、Paris Agreement 等）对接
6. **未来研究方向**

> 示例局限性表达（Zheng et al. 2023, Nature Comm.）：
> *"Our global-scale findings have a few limitations. Harnessing and reaching a globally optimized utilization of abandoned cropland will require overcoming the hurdles in global coordination... these limitations do not undermine the utility of our global-scale findings but rather recognize the importance of across-scale information."*

### 4.2 Conclusion（经济学类）

- 通常3-5段，纯文字
- 第一段：重申识别策略和核心结论
- 第二段：政策含义
- 第三段：局限性和对未来研究的建议

---

## 五、语言表述习惯

### 5.1 Hedging（不确定性表达）

顶刊论文非常重视 Hedging，尤其在 Discussion 中：

| 中文意思 | 常用表达 |
|---------|---------|
| 可能 | *may / might / could / are likely to* |
| 表明 | *suggest / indicate / imply* (≠ prove/show) |
| 估计 | *we estimate / we project* |
| 假设 | *assuming that / under the assumption that* |

**核心原则**：Results 用 **"we find / we estimate"**（实证），Discussion 用 **"suggest / indicate / may"**（推断）

### 5.2 精确量化

- 首次出现一定给出精确数字：`3.6 Mha yr⁻¹`
- 后续可写 `~3.6 Mha` 或 `this rate`
- 百分比变化：**相对变化**（-27%）vs **绝对变化**（-1.2 t/ha）要分清

### 5.3 主动 vs 被动语态

| 场景 | 建议语态 | 示例 |
|------|---------|------|
| 方法描述 | 被动为主 | *"We estimated... using..."* 或 *"Models were calibrated..."* |
| 结论陈述 | 主动 | *"We find that..."* |
| 政策建议 | 被动/虚拟 | *"should be considered / could potentially..."* |

> **Nature 系**偏向 **we** 主动式（科学叙事感更强）
> **经济学期刊**两者均用，理论推导段常用被动

### 5.4 连接词与段落过渡

| 功能 | 常用词 |
|------|------|
| 递进 | furthermore, moreover, additionally, building upon |
| 转折 | however, yet, in contrast, nevertheless |
| 因果 | thereby, consequently, as a result, thus |
| 并列 | collectively, together, combined |
| 量化说明 | specifically, for instance, in particular |

---

## 六、Figure 标题写法规范（重点）

### 6.1 基本格式

```
Fig. X | [描述整图主题的名词短语或简短句]. [对各分图/关键信息的补充说明].
```

- **期刊差异**：
  - Nature / Nature Comm.：`Fig. X |` 竖线格式
  - PNAS / Science：`Fig. X.` 句号格式
  - AER / JPE：通常 `Figure X.` 加完整句

### 6.2 第一句：图的主题（必须精练）

第一句是标题核心，**必须用名词短语或简洁陈述句**，说明图展示的是**什么**。

| ✅ 好例子 | ❌ 差例子 |
|---------|---------|
| *"Net cropland conversion 2008–16."* | *"This figure shows cropland changes."* |
| *"Global abandoned cropland: extent, suitability, and potential."* | *"Map of global abandoned cropland."* |
| *"Changes due to the RFS."* | *"Figure showing RFS impacts on agriculture."* |

### 6.3 后续句：分图说明

对 **(A)、(B)、(C)** 等分图逐一或成组解释：

```
(A) [子图1的内容]. (B) [子图2的内容]. [补充解读或说明颜色/坐标轴含义].
```

> 示例（Lark et al. 2022, PNAS）：
> *"Fig. 1. Observed and BAU estimates for crop prices. (A) Corn. (B) Soybeans. (C) Wheat. Vertical bars represent the 95% CIs for each BAU spot price. Each year denotes a crop year; e.g., 2006 is September 2006 to August 2007 for corn..."*

> 示例（Zheng et al. 2023, Nature Comm.）：
> *"Fig. 1 | Global abandoned cropland: extent, suitability, and potential. Abandoned cropland extent (a) and binary maps of suitable area for recultivation and reforestation (b). Proportions (donut chart) and spatial distribution (maps) of four suitability types... The color scales are categorized by every 20th quantile..."*

### 6.4 Figure 标题的时态

- 描述**图示内容**：**一般现在时**（"Maps represent..."、"Values are displayed..."）
- 描述**研究发现**：**过去时**（"We found that..."、"Conversion was concentrated..."）

### 6.5 Figure 标题中数字/单位的写法

- 坐标轴单位写在括号内：`Nesting opportunities (pairs mi.⁻²)`
- 颜色比例说明放在最后：`Positive numbers indicate an increase due to the RFS.`
- 聚合说明：`Field-level results were aggregated to the county level for enumeration and visualization.`

---

## 七、Table 标题写法规范

### 7.1 基本格式

```
Table X. [描述表格主题的名词短语]. [可选：补充句说明列/行的含义]
```

| 期刊 | 格式 |
|------|------|
| AER / JPE | `Table 1.` + 完整说明句 |
| PNAS | `Table 1.` + 短语 |
| Nature Comm. | `Table 1 |` + 名词短语 |

### 7.2 示例

> *"Table 1. Net changes due to the RFS"* （PNAS）

> *"Table 1 | The amount of abandoned cropland allocated for recultivation and reforestation and the corresponding food production potential and climate change mitigation potential of four representative scenarios (see Methods for detailed scenario narratives)"* （Nature Comm.）

### 7.3 列标题规范

- 列标题要包含**单位**：`Mha y⁻¹`、`g CO₂e/MJ`
- 有统计量的列需标明：`(95% CI lower limit)` / `(mean ± SD)`

---

## 八、Notes 写法规范（重点）

Notes 是图表下方的补充说明，作用是**解释缩写、处理细节、统计说明、免责说明**。

### 8.1 Table Notes 的标准结构

```
[统计说明]. [缩写注释]. [特殊情况说明]. [数据来源（如需）].
```

**常见内容模块：**

| 模块 | 功能 | 示例 |
|------|------|------|
| 统计说明 | 解释显著性符号 | `*p < 0.1, **p < 0.05, ***p < 0.01` |
| 固定效应说明 | 说明FE控制 | `All regressions include year and county fixed effects.` |
| 标准误类型 | 说明SE聚类 | `Robust standard errors clustered at the state level in parentheses.` |
| 样本说明 | 说明观测数 | `Observations are at the county-year level.` |
| 缩写注释 | 解释列/行名 | `%Δ from BAU = percent change from BAU` |
| 百分比计算方式 | 解释指标构成 | `The combined potential (A + B; %) is calculated by the sum of achieved food production potential (A; %) and climate change mitigation potential (B; %).` |

**示例（PNAS, Lark 2022, Table 1 Notes）：**
> *"%Δ from BAU = percent change from BAU; i.e., the incremental effect of the 2007 expansion of the RFS; %Δ per BGY = percent change per BGY increase in ethanol demand."*

**示例（Nature Comm., Zheng 2023, Table 1 Notes）：**
> *"\*: Values in parentheses specify the percentage of abandoned cropland allocated, for either recultivation or reforestation, out of the total suitable extent for recultivation (61 Mha, 100%) and reforestation (83 Mha, 100%) or the percentage of the achieved potential out of the maximum achievable food production potential (363 Pcal yr⁻¹, 100%)...\*\*: The combined potential (A + B; %) is calculated by the sum of achieved food production potential (A; %) and climate change mitigation potential (B; %)..."*

### 8.2 Figure Notes 的标准结构

Figure Notes 通常**融合在标题内**（不像表格单独列出），但有时以斜体或 Note: 开头的单独说明块出现：

```
Note: [方法说明或免责]. [数据定义]. [聚合/可视化处理说明].
```

**示例（Mérel & Gammans 2021, AJAE, Figure 1 Note）：**
> *"Note: Three locations are depicted. Thick curve: long-run response to climate. Thin curves: short-run responses to weather conditional on climates. Dots: data points for a typical year t. Arrows: error terms."*

**示例（Lark et al. 2020, Nature Comm., Fig 2 caption 内嵌）：**
> *"The values for each year reflect the gross areas of cropland expansion and abandonment that occurred between that year's growing season and that of the previous year—i.e., conversions for 2008–09 are reported as '09."*

### 8.3 Notes 的语言风格

- 用**名词短语**或**简洁陈述句**，不用冗长从句
- 首字母大写，句末加句号
- 统计显著性符号用 `†` 或 `*` 系列，在 Note 里统一解释
- **不解释显而易见的内容**（如"the x-axis shows years"）

---

## 九、Significance Statement / Abstract 写法

### 9.1 PNAS Significance Statement

PNAS 要求一个 **Significance Statement**（约120词），面向非专业读者：
- 第1句：研究的大背景和重要性
- 第2句：填补了什么空白
- 第3-4句：核心发现
- 第5句：政策/科学含义

> 示例（Lark et al. 2022）：
> *"Biofuels are included in many proposed strategies to reduce anthropogenic greenhouse gas emissions... The US Renewable Fuel Standard is the world's largest existing biofuel program, yet despite its prominence, there has been limited empirical assessment of the program's environmental outcomes. Even without considering likely international land use effects, we find that the production of corn-based ethanol in the United States has failed to meet the policy's own greenhouse gas emissions targets and negatively affected water quality... Our findings suggest that profound advances in technology and policy are still needed to achieve the intended environmental benefits."*

### 9.2 Abstract 写法

**自然科学类（Nature格式）**：一段式，100-250词
- 前1-2句：背景与问题
- 中间：方法与数据（简写）
- 后半：核心发现（含具体数字）
- 最后1-2句：意义

> 关键词：*"Here we..."*（方法转折）、*"We find / We estimate / We project..."*（结果）、*"These results indicate..."*（意义）

**经济学类（AER/JPE格式）**：一段式，150字左右，高度浓缩
- 直接点明因果问题 + 识别策略 + 主要结论

---

## 十、学科差异对比总结

| 维度 | 经济学（AER/JPE/AJAE） | 自然科学（Nature/PNAS/Science） |
|------|----------------------|-------------------------------|
| 结构 | Introduction篇幅大，重点在识别策略 | Results结构化，Discussion解读 |
| 图表 | 以回归表为主，图为辅 | 图为主，彩色地图/多面板图 |
| Figure标题 | 较长，解释变量和数据处理 | 简洁名词+分图说明 |
| Table Notes | 固定效应、SE聚类、显著性 | 数据定义、单位、场景说明 |
| 文字风格 | 技术性、精准、方程式 | 叙事性、全球视野、政策导向 |
| 缩写使用 | 大量（FE、IV、OLS等） | 适度，首次写全称 |
| 因果声明 | "identifies / estimates the causal effect" | "suggests / indicates" |

---

## 十一、常见错误与改进建议

| 常见错误 | 改进方向 |
|---------|---------|
| Figure 标题只写"Map of X" | 加入时间范围、关键发现或子图解释 |
| Notes 只有单位，没有统计说明 | 补充 SE 类型、FE 控制、显著性标准 |
| Results 直接罗列数字 | 每段先写 topic sentence（论断） |
| Discussion 重复 Results | Discussion 要升华解读、对比文献、说机制 |
| Introduction 综述太长 | 每篇文献只用1-2句概括，聚焦研究缺口 |
| Hedging 不够 | Discussion 中用 suggest/indicate/may 替代 show/prove |

---

*本报告基于以下文章：Lark et al. (2022, PNAS); Zheng et al. (2023, Nature Comm.); Hultgren et al. (2025, Nature); Lobell et al. (2025, PNAS); Lark et al. (2020, Nature Comm.); Mérel & Gammans (2021, AJAE); Schlenker & Roberts (2009, PNAS); Lobell et al. (2011, Science) 及其他4篇。*
