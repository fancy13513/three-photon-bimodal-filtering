# Prior work and proof audit / 查新及手工复核

检索范围为公开网页、原论文及 arXiv，词组包括 three photon interference mixed states triad phase bounds, dimension witness tritter, mixed discriminant quantitative Rado, stable homogeneous polynomial capacity。非系统综述，不能排除等价的混合判别式不等式、矩阵秩稳定性或量子态比较文献。以下是本次核实的边界。

* [Menssen et al.](https://arxiv.org/pdf/1609.09804) 式 4 和混态附录已给出三端口规律。平方振幅重叠才是本文 v。三元相位、成对数据不足及符合公式均已有先例。
* [Jones et al.](https://arxiv.org/pdf/2201.04655) 式 5 的量子比特结果化为 9P=S，精确吻合平面极限。其不同输出事件可以感知额外信息。本文只用 111 及成对运行。
* [Giordani et al.](https://iris.uniroma1.it/retrieve/e383532b-f5a5-15e8-e053-a505fe0a3de9/Giordani_Witnesses%20of%20coherence_2021.pdf) 第 3、6 页的维数检验使用重叠坐标与量子比特可行域的距离。这里控制实际输入的投影损失。负号与正号格拉姆例子在该坐标空间为同一点。
* [Gurvits](https://arxiv.org/abs/0711.3496) 摘要中的次数因子在三元情形最小为 (1/2)(2/3)^2。本文用其一般稳定多项式定理，未假定三个矩阵双随机。[较早的混合判别式结果](https://arxiv.org/abs/math/0406420) 的双随机前提不能直接套用。
* 待进一步查新的是把谱尾和最小可见度间隔一起引入容量估计、给出与饱和构造配套的滤波误差界。结论可能是已有数学工具的直接应用。未声称首次发现。

## Independent hand checks

1. Expand e3(M) as ((tr M)^3 − 3 tr M tr M² + 2 tr M³)/6. Its xyz term is (6 − 6S + 12 Re T)/6. This independently fixes the lack of a factorial in the minor calculation. Six times the antisymmetric probability gives the same normalization. Three orthogonal inputs have D=1, P=2/9. Identical pure inputs have D=0, P=1/3.
2. For a fixed plane, averaging each sample's rejection then minimizing costs at least the average of the individual minima. Reversing this inequality would invalidate the upper proof. Pure spectra have tail ≤1. Mixed spectra need the constant extension, e.g. three copies of I/m have L=3−6/m and D=(1−1/m)(1−2/m), tending to 3 and 1. Hence the plateau is approached in high dimension, without proving sharpness for each fixed L>1.
3. In the capacity argument the largest two weights can belong to any pair. The minimum gap is essential. The duplicate example keeps the other gaps large. Three equal mixed densities do not trigger the duplicate exception unless pure. As a second check of the zero set, Rado's independent representative criterion for the three spectral bases requires all pair spans ≥2 and total span ≥3, exactly the gap and tail conditions. The quantitative proof does not rely on that criterion.
4. Correlated example uses pair runs preserving the corresponding joint marginals. Conditional pure contractions average to swap expectations, not products of unconditional marginals. Deterministic error intervals do not cover uncontrolled drift. The code compares trace and inclusion-exclusion on exact rationals, then uses numerical eigvalsh only for complex tails. Unexpanded symbolic equality initially failed and passed after canonical expansion. No randomized test substitutes for the universal quantifiers.

## 本科论文适用性

适合有量子光学、线性代数背景的本科理论论文。可先独立推导六种置换、上界及饱和态，完成成对数据对照与误差传播。下界作为进阶章节，明确引用稳定多项式定理并答辩解释求导、极限及容量归一化。可选后续工作为优化下界常数，或加入有标定界的非理想三端口。当前无实验验证，不能据此承诺发表或毕业评审结果。
