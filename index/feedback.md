# Two checks from v0.1

[Chapter 5](../paper/v02/feedback.tex) develops two observations by [@itzikgolo](https://github.com/itzikgolo) in the public review threads. Both comments disclosed ChatGPT assistance. We worked through the calculations again. The two upstream geometric inputs remain assumptions for these checks.

## R03 · Ratio two

[Comment](https://github.com/Kyf-eng/gln-informalization/issues/3#issuecomment-8202081612) · [v0.1 proof](../paper/sign/strings.tex#L23-L50) · [v0.2 §5.1](../paper/v02/feedback.tex#L15)

- [ClassRing](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/ClassRing.lean#L40-L42) separates the numerical kernel from the ideals of local vanishing.
- [String](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/String.lean#L48-L83) uses the equality $DR=0$ in the ring. For general $\rho$, the residual is $(2-\rho)B\xi$. At $\rho=2$ the [extended vanishing rule](../paper/sign/generic.tex#L54-L68) applies with the specified local condition. The class it places in the kernel already equals $D\xi^2$. This step needs no ideal property of the kernel.
- Still assumed here are the [local rules](../paper/sign/statement.tex#L79-L100) and the extended implication. The calculation is a clarification of their use.

## R04 · Replication

[Comment](https://github.com/Kyf-eng/gln-informalization/issues/4#issuecomment-8202080428) · [v0.1 proof](../paper/sign/correction.tex#L191-L200) · [v0.2 §5.2](../paper/v02/feedback.tex#L50)

- [Main02, sign_free](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Main02.lean#L148-L169) gives the replication argument. Its use requires a constant uniform across finite presentations. Every original row is retained, even if its numerical degree vanishes.
- The fixed-budget bound in Proposition 5.2.1 supplements the limiting argument. With $s$ retained rows, $T\ge s$ copies and total weight $W$, the worst minimum loss is $(T+1)W^2/(T-s+1)$. Concentrating all weight in one row attains it.
- This only optimizes the scalar replication cost. The preceding geometric estimate is outside the check. The [exact checks](../checks/README.md) include the empty family separately.
