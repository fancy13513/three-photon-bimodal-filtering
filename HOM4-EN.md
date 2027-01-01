# Three photons and a common two-mode filter

**Theory note · independent sources · finite dimension**

Can interference bound the mean rejection probability of the best common two-mode internal filter without reconstructing the states? We give a sharp upper envelope for the measured determinant at small leakage and a converse conditioned on pair separation. The filter itself is not identified.

## 1  Observable and claim

Inject one photon per port of a lossless Fourier tritter. Internal states $A,B,C$ are stationary, independent positive matrices of trace one on the same complex space of dimension $m\ge3$ (pad with zeros). Optics act only on paths. Ideal detectors ignore internal modes. In separate balanced two-port runs measure HOM visibilities $v_{ij}=\mathrm{Tr}(\rho_i\rho_j)$ against a distinguishable baseline. Write

$$S=\sum_{i<j}v_{ij},\quad \delta=1-\max_{i<j}v_{ij},\quad T=\mathrm{Tr}(ABC).$$

For one count per output, the known Fourier law [1] gives

$$9P_{111}=2-S+4\mathrm{Re}\,T,\qquad D=(9P_{111}-S)/2=1-S+2\mathrm{Re}\,T.$$

Indeed the six assignments have amplitudes $3^{-3/2}\omega^{\sum_j j\sigma(j)}$ for indices 0 to 2 and $\omega=e^{2\pi i/3}$. Grouping cross terms by relative permutation gives weights $2,-1,2$ in units of $1/9$ per identity, swap and cycle respectively. Internal contractions give $1,v_{ij},T$ or its conjugate. Independent averaging extends the pure calculation by multilinearity.

Let $L$ sum the eigenvalues after the largest two of $H=A+B+C$. Equivalently $L=\min_P\mathrm{Tr}[(I-P)H]$ over rank-two orthogonal projections, by maximizing the captured diagonal weight in the eigenbasis. The mean rejection is $L/3$ for equal input priors.

**Theorem**  For every such triple,

$$\boxed{\frac{2}{27}\delta L\le D\le f(L)},\quad f(u)=r(3-r)^2/4,\quad r=\min(u,1).$$

\newpage

## 2  Proof and constants

Draw one normalized vector independently from each spectral ensemble. The Gram determinant of these vectors has expectation $D$ by expansion. For one draw, the sum of the three projectors and the Gram matrix share nonzero eigenvalues (singular value decomposition). With smallest Gram eigenvalue $u\in[0,1]$, the other two sum to $3-u$. Their product is at most $(3-u)^2/4$. Thus the determinant is at most $f(u)$. The minimum of linear costs is concave, so $\mathbb E u\le L$. Since $f''(u)=(6u-12)/4$ below one and the slope joins zero at one, Jensen gives the upper bound.

For every $u$ from zero to one, take three planar unit vectors at mutual angles of 120 degrees, multiply by $\sqrt{1-u/3}$ and add the same perpendicular component of length $\sqrt{u/3}$. Their planar sum vanishes and planar frame operator before scaling is $3I_2/2$. The spectrum is exactly $((3-u)/2,(3-u)/2,u)$. Thus even the linear constant $9/4$ at zero cannot decrease.

For the converse let $e_k$ denote the elementary symmetric sum of eigenvalues. Set $M=xA+yB+zC$ and $p=e_3(M)$. The polynomial $\det(tI+M)$ is nonzero when all four variables have positive imaginary parts, by the positive definite imaginary part. Its coefficients are nonnegative by factoring each matrix into columns and applying Cauchy–Binet. Differentiating $m-3$ times in $t$ and setting $t=0$ gives $(m-3)!\,p$. Stability persists by univariate Gauss–Lucas (leading coefficient in $t$ constant) and the Hurwitz limit from $t=i\epsilon$, unless identically zero. Homogeneity rotates upper to right half-planes.

The coefficient of $xyz$ equals $D$ by selecting one column from each source in Cauchy–Binet and summing squared minors. If $p=0$, then $H$ has rank at most two. Otherwise Gurvits [4] for nonnegative stable homogeneous cubics in three variables gives

$$D\ge(3!/3^3)\inf_{x,y,z>0}p/(xyz).$$

\newpage

## 3  Capacity, degeneracy and measurement

For each positive assignment relabel sources together with variables so $x\ge y\ge z$. Writing $\lambda_i$ for eigenvalues of $M$, every omitted-pair sum below is at least the tail of $M$, hence at least $zL$ by $M\ge zH$ and the projection minimum. Therefore

$$3p=\sum_{i<j}\lambda_i\lambda_j\sum_{k\ne i,j}\lambda_k\ge zL e_2(M)\ge zLxy\delta.$$

Indeed $2e_2=(\mathrm{Tr}M)^2-\mathrm{Tr}(M^2)$ gives coefficient $1-\mathrm{Tr}(AB)$ for $xy$, with all remaining terms nonnegative. This proves the uniform bound before taking the infimum. Optimality of the lower constant remains open here.

For $\delta>0$, zero signal is equivalent to a common plane. When $\delta=0$, equality in Hilbert–Schmidt Cauchy–Schwarz forces two identical pure states, so the signal vanishes regardless of the third. In diagonal notation take

$$A=(1,0,0),\quad B=(1-t,t,0),\quad C=(0,1/2,1/2),\quad 0\le t\le1/3.$$

Then $L=1/2,\ \delta=t,\ D=t/2$ from the single distinct assignment. No uniform replacement by $c\delta^\alpha L$ with $c>0,\alpha<1$ is possible for positive gaps.

![](bounds.png){width=68%}

\newpage

## 4  What the data resolve

Take pure Gram matrices with unit diagonal and all off-diagonals $+1/2$ or all $-1/2$. Both are physical by spectra $(2,1/2,1/2)$ and $(0,3/2,3/2)$. Both give $S=3/4$ and the same complete pair data. Yet $P_{111}$ is $7/36$ versus $1/12$, and $L$ is $1/2$ versus zero. An overlap-only test [3] must allow a plane for both. For the first triple our easy linear estimate already certifies $L\ge 2/9$.

With simultaneous absolute errors $a$ on the probability and $b$ on each visibility, set $h=(9a+3b)/2$ and $g=1-\max\hat v_{ij}-b$. For compatible data,

$$\frac49\max(0,\hat D-h)\le L,\qquad L\le\frac{27(\hat D+h)}{2g}\quad(g>0).$$

The first bound can be tightened by inverting $f$ on $[0,1]$. For example $\hat D=0.001,\ h=0.0002,\ g=0.6$ gives mean rejection at most 0.009. The errors must include calibration uncertainty. No sampling confidence is assumed. Correlated inputs invalidate the converse: choose a uniformly random ordered pair of different basis labels among three and randomly place two copies of the first and one of the second. Every shot has zero determinant and mean swap overlaps $1/3$, but all marginals are $I/3$ and $L=1$. This also explains why source independence cannot be inferred from the two types of measurements alone (a planar pure triple with squared overlaps $1/3$ exists by a Gram phase with cosine zero).

## Sources

[1] Menssen et al., [Distinguishability and many-particle interference](https://arxiv.org/abs/1609.09804), Eq. 4 and appendix.



[2] Jones et al., [Distinguishability and mixedness in quantum interference](https://arxiv.org/abs/2201.04655), Eq. 5.



[3] Giordani et al., *Witnesses of coherence and dimension from multiphoton indistinguishability tests* (2021).



[4] Gurvits, [Van der Waerden/Schrijver-Valiant like Conjectures and Stable ...](https://arxiv.org/abs/0711.3496).

