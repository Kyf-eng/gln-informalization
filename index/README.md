# From the Lean statements to the draft

All links use [`9924a353b78b2920c20fdf585ae0e302d6206451`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). Compare the [challenge statement](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37736) and the [solution](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L291). The challenge supplies the target. The proof terms belong to the solution.

| Target | Current scope |
|---|---|
| [Standard and pair assertions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L132-L137) | Chapter 4 covers a conditional rank-one criterion. Chapters 1–3 address a geometric ingredient of the higher-rank argument. Chapters 6–12 give a conditional deduction for a partial Euler product in rank at least two. The input data on chains, the unramified Ramanujan theorem, the passage to completed functions and the pair assertions remain outside the deduction. |
| [Automorphic assertions and Sato–Tate](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L178-L188) | Outside v0.2. |

## Chapter concordances

| Notes | First upstream file | What remains to check |
|---|---|---|
| [1. Sign](sign.md) | [HodgeSign/Defs](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Defs.lean) | The abstract hypotheses and the proof of the quantitative bound |
| [2. Powers](powers.md) | [HodgeSign/VarietyPowers](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/VarietyPowers.lean) | Realization, [products](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Variety/Product.lean), [top degree](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Families/TopDegree.lean), [localized vanishing](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/LefschetzLift/Main.lean) |
| [3. Local tests](null.md) | [Complexes/Devissage](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Complexes/Devissage.lean) | Hypothesis 3.1.5 and the class of admissible tests |
| [4. Hecke zeros](hecke.md) | [Hecke/Defs](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Defs.lean) | The quotient estimates assumed in Lemma 4.1.2 |
| [5. Feedback](../paper/v02/feedback.tex) | [String.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/String.lean#L48-L83) and [Main02.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Main02.lean#L148-L169) | The ratio-two identity and a sharp finite allocation bound. See [the comparison](feedback.md). |
| [6. Orthogonality](../review/four-steps.md) | [PolarisationCost](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/PolarisationCost.lean) | The four-step perturbation, its unit-coefficient proof and margin bound are expository additions. |
| [6–10, 12. From classes to a partial product](transfer.md) | [CuspForms/Main](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/CuspForms/Main.lean) | Trace the inputs and dependencies of Theorem 7.2.11, especially Definition 8.2.6 and equation (7.2.1). |
| [11. Generating series](series.md) | [GeneratingSeries/Main](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/GeneratingSeries/Main.lean) | Check the estimates for the class-valued series under the given setting. |
| [12. Boundary](edge.md) | [ThetaLift/ZeroDifferences](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/ThetaLift/ZeroDifferences.lean) | Review the passage from the balanced theta lift to the exclusion of adjacent zeros. |

The labels in these tables can be searched in the LaTeX files. They identify corresponding arguments, including places where the exposition takes a different route. They do not certify equivalence. [Choose a specific check](../review/README.md).
