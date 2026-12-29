# Review one argument

These questions are open invitations. Pick a small part, even if someone else is already reading it. Two independent checks are useful. The pages below are **printed page numbers** in [v0.1](../GLn-v0.1.pdf). The PDF viewer may count three extra front pages.

**1.** Pick a question. **2.** Check the existing thread or open one. **3.** Post what you tried and which step you trust or doubt. A GitHub comment is enough. No build or account on a separate platform is required.

[All review discussions](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+review) · [Report an unrelated issue](https://github.com/Kyf-eng/gln-informalization/issues/new/choose) · [How to contribute](../CONTRIBUTING.md)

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
