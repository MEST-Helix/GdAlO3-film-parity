# GdAlO₃ 薄膜：磁性原子面奇偶性与交错自旋劈裂

**[直接在 GitHub 阅读全文](GdAlO3.md)** · [打开 PDF 原文](https://mest-helix.github.io/GdAlO3-film-parity/GdAlO3.pdf) · [逐页阅读](https://mest-helix.github.io/GdAlO3-film-parity/paper.html) · [英文研究网页](https://mest-helix.github.io/GdAlO3-film-parity/)

如果点击 `GdAlO3.pdf` 后出现空白或加载失败，请打开文件列表中的 **[GdAlO3.md](GdAlO3.md)**。该版本含正文、公式、插图与表格，不依赖 GitHub 的 PDF 预览器。

[算例索引](cases.csv) · [English](README.md) · [复现方法](REPRODUCING.md)

本包包含 23 个主要算例及复核脚本。对中性、两面等价、无 SOC 的 G 型薄膜，奇数个 Gd 面允许自旋劈裂。四种弛豫结构中，五层 GdO 终止薄膜的劈裂最强（20.00 meV）。四种薄膜的平行态能量均更低；[七层 AlO₂ 与 GdO 的弛豫能差](stage7/table1-seven.csv)分别为 −52.28 与 −60.31 meV/Gd。

2026 年 12 月 31 日修订稿更新了参考文献 [3]、[4]。[图 1(b)](arxiv/analysis/Fig1.png) 展示相邻两个 GdO 面中的 8 个 Gd 位点。每个面内的 4 个磁矩两两抵消，层间近邻磁矩反平行，体现了共线 G 型反铁磁的零净磁矩。

在仓库根目录执行：

```sh
python3 reproduce.py
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py --figures
python check_parity.py
```

首行只用 Python 标准库检查 SHA-256 清单、算例及输入。后两步重建四幅图并复核六份数据表，另核验 30 个理想薄片的对称操作。图表写入 build/，不修改原始数据。可用 `tectonic build/GdAlO3.tex` 编译论文。以上操作不调用 QE。

图 2(a)、(d) 用灰阶和相同的 ±8 μeV 横轴呈现 PT 保护简并下的数值残差。(b)、(c) 用蓝橙两色呈现以 meV 计的镜像反号。七层 GdO 的[独立精度复核](arxiv/analysis/pt_check.csv)只收紧固定势对角化阈值，未改变自洽密度。

如需独立运行 QE，请按 [复现说明](REPRODUCING.md) 准备赝势，使用 inputs/ 中的起算文件。原始阶段目录中的 pw.in 有些需要历史断点，不能直接复用。此仓库不包含波函数、完整电子密度、赝势或全部中断记录，也未将亚 meV 劈裂表述为已完成密网格收敛的结论。

引用请见 [CITATION.cff](CITATION.cff)。本快照未指定开放许可；未明确授权的再分发或使用请咨询作者。
