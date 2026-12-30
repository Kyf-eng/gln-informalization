# Review one argument

These questions are open invitations. Pick a small part, even if someone else is already reading it. Two independent checks are useful. All page numbers refer to the printed page in the specified version.

**1.** Pick a question. **2.** Check the existing thread or open one. **3.** Post what you tried and which step you trust or doubt. A GitHub comment is enough. No build or account on a separate platform is required.

[All review discussions](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue) · [Report an unrelated issue](https://github.com/Kyf-eng/gln-informalization/issues/new/choose) · [How to contribute](../CONTRIBUTING.md)

## New in v0.2

[Short note](../output/pdf/four-steps.pdf) · [Book](../output/pdf/GLn-v0.2.pdf) · [Review record](four-steps.md) · [Run the checks](../checks/README.md)

For a first independent attempt, read the question and the indicated statement before the supplied review record. The page numbers are printed in the document. In the book the viewer counts five additional front pages.

### R09 · Does common scaling preserve the two presentations?

**Lean · inequalities** · [Short note, Lemma 5, pp. 5–6](../paper/v02/scaling.tex)

The unscaled effective term has an inner coefficient as large as $\varepsilon^{-3}$. Recompute both representations after multiplying the whole test vector by $\varepsilon^3$. Can the same outer bound be chosen before the perturbation?

Check the unit cap, inverse cost threshold and the two residuals against [the complex estimate](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/ComplexClasses.lean#L94-L112). A direct check of just one of these is useful.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R09+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR09%5D%20Does%20common%20scaling%20preserve%20the%20two%20presentations%3F&body=v0.2%20%C2%B7%20%5BShort%20note%2C%20Lemma%205%2C%20pp.%205%E2%80%936%5D(https%3A%2F%2Fgithub.com%2FKyf-eng%2Fgln-informalization%2Fblob%2Fv0.2%2Fpaper%2Fv02%2Fscaling.tex)%0A%0AThe%20unscaled%20effective%20term%20has%20an%20inner%20coefficient%20as%20large%20as%20%24%5Cvarepsilon%5E%7B-3%7D%24.%20Recompute%20both%20representations%20after%20multiplying%20the%20whole%20test%20vector%20by%20%24%5Cvarepsilon%5E3%24.%20Can%20the%20same%20outer%20bound%20be%20chosen%20before%20the%20perturbation%3F%0A%0ACheck%20the%20unit%20cap%2C%20inverse%20cost%20threshold%20and%20the%20two%20residuals%20against%20%5Bthe%20complex%20estimate%5D(https%3A%2F%2Fgithub.com%2Fconstantterm%2Fgln%2Fblob%2F9924a353b78b2920c20fdf585ae0e302d6206451%2FGaussianModel%2FAllRanks%2FHodgeSign%2FComplexClasses.lean%23L94-L112).%20A%20direct%20check%20of%20just%20one%20of%20these%20is%20useful.%0A%0APlease%20give%20a%20calculation%2C%20a%20counterexample%2C%20or%20the%20first%20inference%20you%20could%20not%20verify.%20Partial%20checks%20are%20useful.%20Indicate%20any%20use%20of%20AI%20and%20what%20remains%20unchecked.)

### R10 · Can four unequal increments improve the margin?

**First review · inequalities** · [Short note, Proposition 6, p. 7](../paper/v02/certificate.tex)

Under the three displayed cost bounds, can the ratio of the margin to the weight gap exceed $1/5$ at four steps? Try to find a counterexample, or derive the bound without reading our proof.

Give an explicit weight tuple or an inequality. Check the equality cases at $m=8$ and $m=16$. A different estimate should be identified separately.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R10+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR10%5D%20Can%20four%20unequal%20increments%20improve%20the%20margin%3F&body=v0.2%20%C2%B7%20%5BShort%20note%2C%20Proposition%206%2C%20p.%207%5D(https%3A%2F%2Fgithub.com%2FKyf-eng%2Fgln-informalization%2Fblob%2Fv0.2%2Fpaper%2Fv02%2Fcertificate.tex)%0A%0AUnder%20the%20three%20displayed%20cost%20bounds%2C%20can%20the%20ratio%20of%20the%20margin%20to%20the%20weight%20gap%20exceed%20%241%2F5%24%20at%20four%20steps%3F%20Try%20to%20find%20a%20counterexample%2C%20or%20derive%20the%20bound%20without%20reading%20our%20proof.%0A%0AGive%20an%20explicit%20weight%20tuple%20or%20an%20inequality.%20Check%20the%20equality%20cases%20at%20%24m%3D8%24%20and%20%24m%3D16%24.%20A%20different%20estimate%20should%20be%20identified%20separately.%0A%0APlease%20give%20a%20calculation%2C%20a%20counterexample%2C%20or%20the%20first%20inference%20you%20could%20not%20verify.%20Partial%20checks%20are%20useful.%20Indicate%20any%20use%20of%20AI%20and%20what%20remains%20unchecked.)

### R11 · Which dominations survive a shorter list?

**Intersection theory · Lean** · [Short note, p. 8 and book, Proposition 6.1.11, pp. 54–55](../paper/tr/frame.tex)

The original terminal condition concerns the twelfth divisor. Check the simultaneous choices for both classes and the final enlargement after the fourth transition.

Compare the last use of each divisor with [the source construction](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/DivisorPolynomials.lean#L144-L172). Can adding a multiple of the majorant invalidate an earlier representation?

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R11+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR11%5D%20Which%20dominations%20survive%20a%20shorter%20list%3F&body=v0.2%20%C2%B7%20%5BShort%20note%2C%20p.%208%20and%20book%2C%20Proposition%206.1.11%2C%20pp.%2054%E2%80%9355%5D(https%3A%2F%2Fgithub.com%2FKyf-eng%2Fgln-informalization%2Fblob%2Fv0.2%2Fpaper%2Ftr%2Fframe.tex)%0A%0AThe%20original%20terminal%20condition%20concerns%20the%20twelfth%20divisor.%20Check%20the%20simultaneous%20choices%20for%20both%20classes%20and%20the%20final%20enlargement%20after%20the%20fourth%20transition.%0A%0ACompare%20the%20last%20use%20of%20each%20divisor%20with%20%5Bthe%20source%20construction%5D(https%3A%2F%2Fgithub.com%2Fconstantterm%2Fgln%2Fblob%2F9924a353b78b2920c20fdf585ae0e302d6206451%2FGaussianModel%2FAllRanks%2FHodgeSign%2FDivisorPolynomials.lean%23L144-L172).%20Can%20adding%20a%20multiple%20of%20the%20majorant%20invalidate%20an%20earlier%20representation%3F%0A%0APlease%20give%20a%20calculation%2C%20a%20counterexample%2C%20or%20the%20first%20inference%20you%20could%20not%20verify.%20Partial%20checks%20are%20useful.%20Indicate%20any%20use%20of%20AI%20and%20what%20remains%20unchecked.)

### R12 · Where is the Ramanujan bound used?

**Automorphic forms** · [Book, §7.2.1, p. 77 and Theorem 7.2.11, p. 93](../paper/tr/partial.tex)

Assume the stated numerical data. Trace one use of the absolute-value-one condition on the unramified parameters. What would break under a weaker bound?

Start with [the product and deleted factors](../paper/tr/zeta.tex#L299) or [the dual tests](../paper/tr/leading.tex#L56). Name the first convergence or nonvanishing inference you checked.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R12+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR12%5D%20Where%20is%20the%20Ramanujan%20bound%20used%3F&body=v0.2%20%C2%B7%20%5BBook%2C%20%C2%A77.2.1%2C%20p.%2077%20and%20Theorem%207.2.11%2C%20p.%2093%5D(https%3A%2F%2Fgithub.com%2FKyf-eng%2Fgln-informalization%2Fblob%2Fv0.2%2Fpaper%2Ftr%2Fpartial.tex)%0A%0AAssume%20the%20stated%20numerical%20data.%20Trace%20one%20use%20of%20the%20absolute-value-one%20condition%20on%20the%20unramified%20parameters.%20What%20would%20break%20under%20a%20weaker%20bound%3F%0A%0AStart%20with%20%5Bthe%20product%20and%20deleted%20factors%5D(https%3A%2F%2Fgithub.com%2FKyf-eng%2Fgln-informalization%2Fblob%2Fv0.2%2Fpaper%2Ftr%2Fzeta.tex%23L299)%20or%20%5Bthe%20dual%20tests%5D(https%3A%2F%2Fgithub.com%2FKyf-eng%2Fgln-informalization%2Fblob%2Fv0.2%2Fpaper%2Ftr%2Fleading.tex%23L56).%20Name%20the%20first%20convergence%20or%20nonvanishing%20inference%20you%20checked.%0A%0APlease%20give%20a%20calculation%2C%20a%20counterexample%2C%20or%20the%20first%20inference%20you%20could%20not%20verify.%20Partial%20checks%20are%20useful.%20Indicate%20any%20use%20of%20AI%20and%20what%20remains%20unchecked.)

## Earlier checks, R01–R08

The original tasks refer to the [v0.1 book](../GLn-v0.1.pdf). In v0.2, Chapter 5 records calculations prompted by [R03](https://github.com/Kyf-eng/gln-informalization/issues/3#issuecomment-8202081612) and [R04](https://github.com/Kyf-eng/gln-informalization/issues/4#issuecomment-8202080428) from @itzikgolo. Both comments disclose ChatGPT assistance. Further independent checks are welcome.

## R01 · Finite sums or limits?

**First review · convex geometry** · [Lemma 1.4.1](../paper/sign/primitive.tex#L25) · p. 9 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/ClassGroups.lean)

The proof determines the closure of the cone. Check the simplex step for a point in the open half-space. Does it yield an actual finite positive expansion, including when the degree is zero?

Give the short argument in your own words or a counterexample. This is an alternate proof, so compare the conclusion with the source.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R01+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR01%5D%20Finite%20sums%20or%20limits%3F&body=v0.1%20%C2%B7%20Lemma%201.4.1%20%C2%B7%20printed%20p.%209%0A%0AThe%20proof%20determines%20the%20closure%20of%20the%20cone.%20Check%20the%20simplex%20step%20for%20a%20point%20in%20the%20open%20half-space.%20Does%20it%20yield%20an%20actual%20finite%20positive%20expansion%2C%20including%20when%20the%20degree%20is%20zero%3F%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)

## R02 · Which hypotheses give the sign?

**Lean · definitions** · [Theorem 1.1.3](../paper/sign/statement.tex#L148) · p. 4 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Defs.lean)

Compare the quantifiers over finite subsets, copies, lines and scalar multiples. Where does real linearity enter, and which valuations are only additive?

Give a two-column comparison of hypotheses. Flag any implication that needs a proof.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R02+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR02%5D%20Which%20hypotheses%20give%20the%20sign%3F&body=v0.1%20%C2%B7%20Theorem%201.1.3%20%C2%B7%20printed%20p.%204%0A%0ACompare%20the%20quantifiers%20over%20finite%20subsets%2C%20copies%2C%20lines%20and%20scalar%20multiples.%20Where%20does%20real%20linearity%20enter%2C%20and%20which%20valuations%20are%20only%20additive%3F%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)

## R03 · Can the kernel be used here?

**Intersection theory** · [Lemma 1.3.2](../paper/sign/strings.tex#L23) · p. 7 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/String.lean)

Follow the ratio-two argument with the numerical kernel treated only as a vector subspace. Is any step using closure under multiplication?

Mark the exact use of the localized Lefschetz implication. Include the smallest missing premise if you find one.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R03+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR03%5D%20Can%20the%20kernel%20be%20used%20here%3F&body=v0.1%20%C2%B7%20Lemma%201.3.2%20%C2%B7%20printed%20p.%207%0A%0AFollow%20the%20ratio-two%20argument%20with%20the%20numerical%20kernel%20treated%20only%20as%20a%20vector%20subspace.%20Is%20any%20step%20using%20closure%20under%20multiplication%3F%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)

## R04 · Does splitting an error change the bound?

**First review · inequalities** · [End of §1.5](../paper/sign/correction.tex#L193) · p. 15 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Main02.lean)

Redo the estimate with one zero weight and two unequal positive weights. Then check the limit for a general finite family. Is any constant allowed to depend on the number of copies?

Give the calculation, distinguishing algebraic replication from the limiting estimate.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R04+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR04%5D%20Does%20splitting%20an%20error%20change%20the%20bound%3F&body=v0.1%20%C2%B7%20End%20of%20%C2%A71.5%20%C2%B7%20printed%20p.%2015%0A%0ARedo%20the%20estimate%20with%20one%20zero%20weight%20and%20two%20unequal%20positive%20weights.%20Then%20check%20the%20limit%20for%20a%20general%20finite%20family.%20Is%20any%20constant%20allowed%20to%20depend%20on%20the%20number%20of%20copies%3F%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)

## R05 · The three-fibre identity

**Toric geometry** · [Equation (2.3.3)](../paper/powers/assembly.tex#L98) · p. 24 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/VarietyPowers.lean)

Derive the identity in the presented ring. Why may a support function be changed on the complement of the zero set after multiplication by the corresponding fibre?

Write a derivation using the relations in §1.1 or identify the extra relation needed.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R05+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR05%5D%20The%20three-fibre%20identity&body=v0.1%20%C2%B7%20Equation%20(2.3.3)%20%C2%B7%20printed%20p.%2024%0A%0ADerive%20the%20identity%20in%20the%20presented%20ring.%20Why%20may%20a%20support%20function%20be%20changed%20on%20the%20complement%20of%20the%20zero%20set%20after%20multiplication%20by%20the%20corresponding%20fibre%3F%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)

## R06 · Which cuts preserve vanishing?

**Derived categories** · [Lemma 3.1.6](../paper/null/tests.tex#L295) · p. 31 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Complexes/Devissage.lean)

Assume Hypothesis 3.1.5. Check both orthogonality estimates in the cut and the passage from multiplication by a product to the two tests.

List the inequalities on the slicing parameters. Distinguish this deduction from the existence of the slicing.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R06+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR06%5D%20Which%20cuts%20preserve%20vanishing%3F&body=v0.1%20%C2%B7%20Lemma%203.1.6%20%C2%B7%20printed%20p.%2031%0A%0AAssume%20Hypothesis%203.1.5.%20Check%20both%20orthogonality%20estimates%20in%20the%20cut%20and%20the%20passage%20from%20multiplication%20by%20a%20product%20to%20the%20two%20tests.%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)

## R07 · The residue at a possible real zero

**Analytic number theory** · [Lemma 4.1.5](../paper/hecke.tex#L214) · p. 38 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/RealZeros.lean)

Test the Fourier projection for a cyclic group of order three. Track the sign in the transform and the approach to the endpoint from the right.

Show exactly why no convergence assertion at the endpoint is required, or identify a missing bound.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R07+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR07%5D%20The%20residue%20at%20a%20possible%20real%20zero&body=v0.1%20%C2%B7%20Lemma%204.1.5%20%C2%B7%20printed%20p.%2038%0A%0ATest%20the%20Fourier%20projection%20for%20a%20cyclic%20group%20of%20order%20three.%20Track%20the%20sign%20in%20the%20transform%20and%20the%20approach%20to%20the%20endpoint%20from%20the%20right.%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)

## R08 · Descent through a non-normal subgroup

**Algebraic number theory** · [Theorem 4.1.6](../paper/hecke.tex#L239) · p. 39 · [Lean source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Frobenius.lean)

Check the subgroup identity for an order-two subgroup of the symmetric group on three letters. Account for the residue degrees of primes over each unramified splitting type.

Supply the three-row count and compare it with the general factor in the formula.

[Find the thread](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R08+in%3Atitle) · [Start a review](https://github.com/Kyf-eng/gln-informalization/issues/new?title=%5BR08%5D%20Descent%20through%20a%20non-normal%20subgroup&body=v0.1%20%C2%B7%20Theorem%204.1.6%20%C2%B7%20printed%20p.%2039%0A%0ACheck%20the%20subgroup%20identity%20for%20an%20order-two%20subgroup%20of%20the%20symmetric%20group%20on%20three%20letters.%20Account%20for%20the%20residue%20degrees%20of%20primes%20over%20each%20unramified%20splitting%20type.%0A%0AMy%20check%20or%20proposed%20approach%0A%0A)
