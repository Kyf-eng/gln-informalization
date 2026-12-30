# Four polarizations under review

[8-page note](../output/pdf/four-steps.pdf) · [Chapter 6](../output/pdf/GLn-v0.2.pdf) · [Proof](../paper/tr/polarisation.tex) · [Rescaling](../paper/v02/scaling.tex) · [Optimization](../paper/v02/certificate.tex) · [Exact checks](../checks/check.py)

**Assessment for v0.2.** I find the local implication valid under the sign estimate and the stated presentation hypotheses. A direct substitution into one source lemma fails its coefficient bound. Scaling both presentations by the same factor repairs that substitution. The note also gives a derivation directly from the real inequality. Both calculations retain a full power of $\varepsilon$ after taking the mixed term.

This is a second, AI-assisted mathematical reading of the four-step draft. The reviewer also wrote the supplementary scaling and optimization arguments. Neither supplement has an independent human referee. No Lean build or kernel replay was performed. The checks stop before constructing the underlying classes and do not verify the other arguments in the book.

## The precise inference

Fix $r\ge1$. One step is one transition $L_j\to L_{j+1}$, so four steps use **five** controlling divisors. Assume Definition 1 and the hypotheses of Theorem 3 in the short note. The claim is

$$
N(\xi\xi^*)=0\quad\Longrightarrow\quad N(\xi\zeta)=0.
$$

The conclusion pairs $\xi$ with $\zeta$ itself. Conjugation already enters the test vector. It cannot be dropped from the test.

The [Lean development](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/PolarisationCost.lean#L41-L55) uses twelve transitions. [Shunia, Proposition 9.5 and the paragraph following it](https://hexagonmath.org/pdf/2612.11294v1#page=30) uses five with equal increments. With all increments equal to $d$, one must have $d<w$ and $kd>2w+2d$, so $k>4$. Our increments $4,8,8,8$ change that restriction. We make no priority claim.

## Checks against the pinned Lean source

The links use revision `9924a353b78b2920c20fdf585ae0e302d6206451`. Read §1.1 of the note first. A bound called $B$ in the note is called $N$ in the Lean sign axiom. The numerical functional $N$ of the note is `num` there.

| Source | What the check uses |
|---|---|
| [Divisors and tame functions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Limit/Defs.lean#L6-L48) | The majorant is positive and convex. Domination means convexity of both $H+u$ and $H-u$. The order $0\le D\le z$ is pointwise and does not imply this domination. |
| [Classes](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Limit/Defs.lean#L55-L81) | Work on tame functions where the class map is linear. The scalar bound for the root norm becomes equality by applying it to the inverse scalar for a nonzero scalar. For convex $H$, normalize by $\max(1,\lvert H\rvert_h)$ and take the normalized function as its own approximant and dominator. The normalized class then has uniformly bounded size by `norm_of`. This gives the required polynomial bound. |
| [Real sign estimate](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Limit/Defs.lean#L82-L88) | With both lengths at most $B$ the loss is $B^c\gamma$. Coefficients, polarization size and accuracy use $M$. The unrestricted natural number $c$ can be increased to at least one since $M\ge B\ge2$. |
| [Comb](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/BoundedCombinations.lean#L9-L10), [Within and Spans](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/BoundedCombinations.lean#L63-L96), [bounds](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Limit/BoundedFamilies.lean#L68-L74), [negligible errors](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Limit/BoundedFamilies.lean#L129-L142) | $B_i$ bounds both lengths and outer coefficient sizes. The note uses $i\ge2$ so polynomial bounds and decay faster than every inverse power give the asymptotic conditions. Finite initial indices may be filled by zero approximants. |
| [Degree and terms](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/ComplexClasses.lean#L9-L36) | The effective divisor contributes linearly to the degree. The **inner** real coefficient enters quadratically and must have absolute value at most one in `terms`. |
| [Complex estimate](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/ComplexClasses.lean#L38-L112) | Real projections preserve the number of terms. Their squares add to $xx^*$. The direct proof puts $K_i B_i$ in the accuracy parameter, with cost at most $B_i^2\gamma_i$ per term. The alternate proof uses only the unit-bound case of `sign_within`. |
| [Admissible products](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/PolarisationCost.lean#L9-L18), [Ladder and Climbs](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/PolarisationCost.lean#L41-L55) | The source parameter equal to 3 grants the second class access to the extra effective terms. Keep this permission for the second class only. Substituting 5 for the literal 3 in the source definition would remove that alternative. The analytic weight $w=5$ in the note is chosen separately. |
| [Successive choices](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/DivisorPolynomials.lean#L144-L172) | The initial choice meets finitely many eventual requirements at once. At each step the next divisor must work for **both** classes. Only the terminal polarization can be enlarged without needing a new product hypothesis. |
| [Degree bounds](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/PolarisationCost.lean#L77-L109), [mixed term](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/PolarisationCost.lean#L145-L194) | The square-zero class kills every term with two copies of $Z$. A final phase choice gives vanishing of the complex number. The note makes the four phase tests explicit. |
| [Frame](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Primitive.lean#L86-L95), [no pair](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/NoPairOfClasses.lean#L10-L26) | These locate the use of orthogonality. The prerequisites in the frame and the two moment computations are separate review questions. |

## Recomputing the perturbation independently

Write $t=(0,4,12,20,28)$, $d_j=t_{j+1}-t_j$ and

$$
H=\varepsilon^{-22}z+\sum_{j=0}^4\varepsilon^{t_j}L_j,\qquad
Y=\varepsilon^3\xi+\varepsilon^8\lambda\zeta^*,\quad |\lambda|=1.
$$

1. **Terminal sign.** A twelve-step hypothesis makes $L_{12}$ nonnegative. It says nothing of the kind about $L_4$. Replace the latter by $L_4+|L_4|_h h$ before forming $H$. The difference is convex. Every earlier domination persists by adding this difference to both signs. Its size is at most twice the old size.
2. **Uniform degrees.** Write $[H]=\varepsilon^{-22}Z+R$. Expand its $(2r-1)$-st power. Multiplication by $Z$ leaves $ZR^{2r-1}$. Multiplication by $[L_4]$ leaves at most one negative power $\varepsilon^{-22}$. A polynomial $D_i\ge1$ independent of $\varepsilon$ bounds $d_H(z)$ and $\varepsilon^{22}d_H(L_4)$. This also works in rank one, where the power is one and an empty product equals the identity.
3. **Costs.** For a $Z[u]U$ term at weight $b=3$ or $8$, put $\varepsilon^{-22}$ into $z$ and $\varepsilon^{t_{j+1}}$ into $u$. The remaining exponent is $22+b-d_j$, so the cost exponent is $2(22+b-d_j)-22$. For $[D]U$ only $b=8$ occurs. Put $\varepsilon^{t_{j+1}}$ into $D$. The remaining exponent is $8-d_j$. Its cost exponent is $2(8-d_j)+t_{j+1}$. The degree comparison uses $D\le z$ and the domination uses $L_{j+1}\triangleright D$. The terminal exponents are $2b+28-22$.
4. **Uniformity.** Choose all presentations, the common outer bound $B_i$ and $D_i$ first. Choose a fixed $q>0$ so that $(B_i^{c+3}+1)D_i i^{-q}\to0$. Set $\varepsilon=i^{-q}$. Now the sizes of $H$, the reciprocal of $D_i\varepsilon^{12}$ and the accuracy cutoff are polynomial. Errors multiplied by any of these fixed polynomials remain negligible. Allowing $B_i$ to depend on $q$ would undermine this choice.
5. **Final phase.** The mixed term is $2\varepsilon^{11}\operatorname{Re}(\overline\lambda N(\xi\zeta))$. The remaining square has exponent 16. The cost has exponent at least 12. Divide by $\varepsilon^{11}$, let $i$ tend to infinity and use $1,-1,\mathrm i,-\mathrm i$. The parity factor $(-1)^r$ cannot obstruct the conclusion because both signs occur.

### What could have gone wrong?

- The unscaled second effective term has inner coefficient $\varepsilon^{-3}$. Moving it to the **outer** coefficient would make the count bound depend on the perturbation. The common scaling proof avoids both problems.
- Without the factor $\varepsilon^{t_{j+1}}$ in the degree of the scaled divisor, the second effective term would have cost exponent zero after scaling. The proof needs the degree saving.
- If the first class could also use the effective terms, the first such term at weight 3 would have inner exponent $-1$ and cost exponent 2. The argument relies on the asymmetry.

## What “optimal” means

Only the three upper bounds in equation (2) of the note are optimized. For their minimum $\ell$, put $\delta=\ell-w$ **before** common scaling, and $m=\max d_j$. The comparison parameter $w$ measures the difference of the two weights on the classes. Common scaling shifts the loss and mixed exponents equally. For the displayed model, $k\le3$ cannot give positive margin. For $k=4$, $\delta/w\le1/5$, with the full family of maximizers in Proposition 6. The ratio refers to $w=5$, not the scaled mixed exponent 11.

Run `python checks/check.py` from the repository root. The script checks all exponent lists and the identities in the [check guide](../checks/README.md). It does not test an automorphic form or establish any of the geometric inputs.

[Review the common scaling, margin or last divisor](README.md) · [Back to the project](../README.md)
