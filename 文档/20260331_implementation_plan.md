# 区域异质性分析复现文件夹构建计划

本计划旨在 /NewDisk/sde/luoyechen/Agents/Regional_Heterogeneity 创建一个标准的复现结构，涵盖 README、数据、代码和输出。

## 目标与边界
- **目标**：整理现有分散的异质性搜索方案（如 v8~v23 调参文件夹、Heterogeneity_Analysis文件夹、独立的总结Markdown），将其统合至 `Regional_Heterogeneity`。
- **限制**：严禁删除任何现有文件，只能通过 `mv` 移动同目录（`Agents`）下文件，或通过 `cp` 复制外部数据。

## 规划目录结构

```text
/NewDisk/sde/luoyechen/Agents/Regional_Heterogeneity/
├── README.md               # 项目复现指南（整合当前的方案总结）
├── docs/                   # 存放相关说明性Markdown
│   ├── 区域异质性方案总结_20260318.md
│   └── 论文修改建议_区域异质性.md
├── data/                   # 依赖数据
│   ├── raw/                # 面板数据等输入文件
│   └── intermediate/       # 中间处理文件（如地理多边形等）
├── code/                   # 执行脚本
│   ├── 1_data_prep/        # （如适用）数据处理代码
│   ├── 2_analysis/         # Stata do files进行回归筛选
│   └── 3_visualization/    # Python 画图代码
├── outputs/                # 各阶段模型结果
│   ├── figures/            # 输出的图表
│   ├── tables/             # esttab输出的RTF表格
│   └── logs/               # 回归的日志与最终 CSV (例如 v23 的最终结果)
└── archive/                # 历史不再作为主线的调参文件夹 (v8-v22 等)
```

## 步骤与待确认项

1. **处理数据依赖**：我们发现底层的 `.do` 回归脚本依赖了项目外层文件夹的数据，具体包括：
   - `/NewDisk/sde/luoyechen/Step1_Data_forRegression_20251224_UpdatedPrice_5Schemes.dta`
   - `/NewDisk/sde/luoyechen/Step1_Data_forRegression_20251207.dta`
   - `/NewDisk/sde/luoyechen/Grid10km_weather_merged1997_2020Mar_Junv2_distributedlag.dta`
   以上文件将被复制（或按您的习惯软链接）到 `data/raw/`。
2. **移动代码与历史探索**：将 `v8` 到 `v22` 的 `lrr_tuning` 文件夹及 `Heterogeneity_Analysis` 打包移入 `archive/` 保存。保留最终确认的 `v23_lrr_tuning` 及相关Python作图代码到 `code/` 与 `outputs/` 中。
3. **输出重构与 README**：创建 `README.md`，将 `区域异质性方案总结_20260318.md` 中关于分组逻辑和复现步骤的部分整合出来，留作标准复现引导。

## User Review Required

> [!IMPORTANT]
> - **关于外部数据导入**：刚才发现在上级目录有约3个DTA外部数据（Step1_Data... 等）。请问您是希望使用硬复制（`cp`）确保独立性，还是使用软链接（`ln -s`）以节省空间？
> - **关于历史工作区归档**：您是否同意将 `v8_lrr_tuning` 到 `v22_lrr_tuning` 以及各种杂散的分析日志统一放入 `Regional_Heterogeneity/archive/` 进行封存，仅提取最终版的 `v23_lrr_tuning` 脚本作为 `code/` 内容？
