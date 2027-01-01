# 三光子共同双模滤波 / Three-photon common filter

先读 HOM4-ZH.pdf 或 HOM4-EN.pdf。两版均有 Markdown 与独立 LaTeX 源。总泄漏 L 是最优共同二维投影下三路拒绝概率之和。核心结果为 2δL/27 ≤ D ≤ f(L)。δ 为一减最大成对可见度，D 为九倍三重符合概率减可见度之和再除二。要求稳定独立单光子源与理想干涉。下界常数未证明最优，未做实验。

## Reproduce / 复现

In a fresh extracted hom4 directory run the following before editing. Use Python 3.12 with sympy, numpy, matplotlib. Keep assertions enabled.

    sha256sum -c SHA256SUMS
    python verify.py
    sha256sum -c SHA256SUMS

Expected PASS covers 680 unordered grid triples with repetition, 24 complex cases, six permutation weights and two sign controls. Generated grid.csv contains exact diagonal vectors, sum of overlaps, determinant, gap and total leakage. complex.txt records matrices, S and D. bounds.png is analytic. Plot file bytes can vary across versions.

Optional regeneration in a disposable copy uses bash build.sh with Pandoc, PyMuPDF, Noto Serif CJK JP and Liberation Serif. It writes preview PNGs one directory above the copy. paper.txt pairs English paragraphs with Chinese translations marked by a leading vertical bar. PDF uses Matplotlib vector outlines so copying text may fail. Use Markdown for searchable text. XeLaTeX format was unavailable here. The standalone .tex files are Pandoc exports for a full XeLaTeX installation with xeCJK and Noto Serif CJK SC, uncompiled. Keep bounds.png alongside them.

查新与人工复核见 audit.md。checkpoints.txt 记录研究节点。内部态空间维数有限但无统一上限。本文为理论草稿，未经过同行评议。
