# From the Lean statements to the draft

All links use [`9924a353b78b2920c20fdf585ae0e302d6206451`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). Compare the [challenge statement](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37736) and the [solution](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L291). The challenge supplies the target. The proof terms belong to the solution.

| Target | Current scope |
|---|---|
| [Standard and pair assertions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L132-L137) | Chapter 4 covers a conditional rank-one criterion. Chapters 1–3 address a geometric ingredient of the higher-rank argument. The standard higher-rank zero exclusion and the pair assertions are not derived here. |
| [Automorphic assertions and Sato–Tate](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L178-L188) | Outside v0.1. |

## Chapter concordances

| Notes | First upstream file | What remains to check |
|---|---|---|
| [1. Sign](sign.md) | [HodgeSign/Defs](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Defs.lean) | The abstract hypotheses and the proof of the quantitative bound |
| [2. Powers](powers.md) | [HodgeSign/VarietyPowers](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/VarietyPowers.lean) | Realization, [products](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Variety/Product.lean), [top degree](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Families/TopDegree.lean), [localized vanishing](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/LefschetzLift/Main.lean) |
| [3. Local tests](null.md) | [Complexes/Devissage](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Complexes/Devissage.lean) | Hypothesis 3.1.5 and the class of admissible tests |
| [4. Hecke zeros](hecke.md) | [Hecke/Defs](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Defs.lean) | The quotient estimates assumed in Lemma 4.1.2 |

The labels in these tables can be searched in the LaTeX files. They identify corresponding arguments, including places where the exposition takes a different route. They do not certify equivalence. [Choose a specific check](../review/README.md).
