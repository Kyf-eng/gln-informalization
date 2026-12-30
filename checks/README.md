# Reproduce the scalar checks

From the repository root run `python checks/check.py` with Python 3.9 or later. Only the standard library is used. No Lean installation or network access is needed.

## The four-step note

[The proof](../paper/tr/polarisation.tex) has three cost estimates. The script evaluates the exponents term by term with no floating point arithmetic. The first two rows use the same cost model for comparison with the source choices.

| Transitions | First kind, minimum | Effective kind, minimum | Terminal, minimum | Mixed |
|---|---:|---:|---:|---:|
| 12 | 4 | 5 | 6 | 3 |
| 5 | 6 | 6 | 6 | 5 |
| 4 | 6 | 6 | 6 | 5 |
| 4 after common scaling | 12 | 12 | 12 | 11 |

For the unscaled comparison let $m=\max d_j$, $t_k=\sum_{j<k}d_j$ and $\delta=\ell-w$. In the notation of [Proposition 6](../paper/v02/certificate.tex), all of the following slacks are nonnegative.

$$
 A=a-w-\delta-2m,\quad C_k=t_k-a-w-\delta,\quad
 P_j=w-\delta+t_j-d_j,\quad U_j=m-d_j .
$$

The script checks three identities on the coordinate basis, which suffices because the expressions are linear. Each right side is a sum of nonnegative terms.

$$
 w-5\delta=A+C_4+2P_0+P_1+U_2+U_3
$$

$$
 m-w-3\delta=A+C_4+P_0+U_1+U_2+U_3
$$

$$
 -w-3\delta=A+C_3+P_0+U_1+U_2
$$

The last identity rules out three steps. Two or one can be padded with trailing zero jumps for this inequality. The script also samples the equality family in quarter units, including both endpoints and a point beyond each. The classification of **all real** maximizers is proved in the note.

## Chapter 5

- R03 checks coefficients of $D\xi,B\xi,\rho B\xi$ after substituting the ring identities. The local vanishing input is a mathematical assumption. Read [the derivation](../paper/v02/feedback.tex) for precisely where it enters.
- R04 enumerates $1\le s\le4$, $s\le T\le s+6$, each weight in $\{0,1,2,3\}$, and every ordered composition of $T$ into $s$ positive integers. That is 2,380 weight/budget cases and 59,612 allocations. The script checks the constructive upper bound, its sharpness on one positive row, the lower bound, the empty family and 100 values of the worked example, using exact rational arithmetic.

The script encodes the expected identities explicitly. It does not parse the LaTeX or check the geometric premises. A proof or counterexample from a different approach is particularly welcome. [Join a review](../review/README.md).
