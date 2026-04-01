# 重构 Figure 6 并整合 Figure 9 面板的实施计划

## 1. 目标描述
将现有的 Figure 6 与 Figure 9 部分内容合并，重组为一个全新的组合图（Figure 6_v2）。同时根据要求去除非必要的图例与参考线，并对字体、标签进行优化。

## 2. 详细修改步骤

### 修改一：重写 Figure 9 脚本 (`figure9_bar_v2.py`)
我们需要将原来的 `plot_panel_a` 和 `plot_panel_c` 抽取出来，改写为独立生成图片的脚本（例如提取到 `generate_fig9_standalone.py` 或直接修改原脚本使之能独立出图）。
- **去除标题与字母标记**：不再调用 `ax.set_title("(a) Required premium")`。
- **Panel A (Required Premium) 改造**：
  - 去除 `ax.axhspan(5, 10)`（即 OECD outlook 区域）及其文本标注。
  - 新增 `National Avg` 的水平虚线（**需要确认该平均值的数据来源或硬编码数值**）。
- **X轴标签 3 行化**：
  将 `REGION_SHORT` 的换行符调整为三行，防拥挤，例如：
  - `"Heartland\nCore"` -> 保持或调整。
  - `"Western-\nSouthern Belt"` -> `"Western-\nSouthern\nBelt"`
  - `"Northern &\nEastern Periphery"` -> `"Northern\n& Eastern\nPeriphery"`
- **全局字体放大 4pt**：
  所有的 `fontsize=17` -> `21`, `20` -> `24`, 刻度字体也要对应放大。
- **独立保存**：分别输出背景透明的高清图，供拼接使用。

### 修改二：重写 Figure 6 拼接脚本 (`figure6_stitch.py`)
- **废除箱线图/提琴图**：删除读取 `Figure6_Premium_Distribution_Box_...` 和 `CalorieLoss...` 的所有代码。
- **构建 2x2 CDF 矩阵**：
  原先 4 张 CDF 图是排成一长条（1x4），现在改为前两行呈现 2x2 的排布（A=Prem2050, B=Prem2100; C=Kcal2050, D=Kcal2100）。
- **组合新的 Bar Charts**：
  将从图 9 独立出来的 Panel A 和 Panel C 放在图 6 的最底下一行（1x2 排布）。
- **重新打标 A-F**：组合完毕后，从左到右、从上到下统一分配字母 A、B、C、D、E、F。

---

## 3. User Review Required

> [!IMPORTANT]
> 在正式执行前，需要您确认以下**两个关键细节**：
> 1. **全图排版顺序**：全新合成的图 6 共有 6 张子图（2 张柱状图 + 4 张 CDF 曲线图）。您希望**柱状图放在第一排**(即 A, B)，然后 **CDF 图作为第二第三排的 2x2**(即 C, D, E, F)？还是 CDF 放在前面？
> 2. **National Avg 的数值**：已依据底层数据计算出加权全美均值，将分别为每个情景绘制对应颜色的虚线（SSP245-2050=5.48%, SSP245-2100=11.94%, SSP585-2050=7.96%, SSP585-2100=31.33%）。
