# Reading the Grand Riemann Hypothesis in Lean

**[Read the 44-page draft](GLn-v0.1.pdf) · [Pick a review task](review/README.md) · [Report a problem](https://github.com/Kyf-eng/gln-informalization/issues/new/choose) · [Find a Lean source](index/README.md)**

Can a one-sided upper bound on primes rule out a zero that makes the prime count *smaller*? Can the Hodge sign survive an error in primitivity? These are two questions from the anonymous [`constantterm/gln` development](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) we are working through in ordinary mathematical language.

**v0.1 is an open, AI-assisted research draft.** We give arguments under explicit hypotheses. The geometric existence results and the complete Grand Riemann Hypothesis remain outside this release. No chapter has been independently refereed.

## Check one argument

You can help without installing Lean, using Git, or reading the whole paper. Choose a question and leave a [review](https://github.com/Kyf-eng/gln-informalization/issues/new?template=review.md) with the page or label and your reasoning. A calculation that fails is especially useful.

| If you know… | Start here | What to check |
|---|---|---|
| Convex geometry | [Lemma 1.4.1, p. 9](paper/sign/primitive.tex#L25) | Does a separation argument give a finite sum or only a limit? |
| Analytic number theory | [Lemma 4.1.5, p. 38](paper/hecke.tex#L214) | Does a Fourier projector isolate the desired residue with the correct sign? |
| Intersection theory | [Equation (2.3.3), p. 24](paper/powers/assembly.tex#L98) | Check the three-fibre computation in the quotient ring. |
| Lean | [Theorem 1.1.3, p. 4](paper/sign/statement.tex#L148) | Compare the hypotheses and quantifiers with [the upstream definitions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/Defs.lean). |

[See all tasks, suggested checks and discussion links →](review/README.md)

## What the draft covers

| Printed pages | Argument | Main dependency |
|---|---|---|
| 1–15 | [Quantitative Hodge sign](index/sign.md) | Powers and boundedness of fibre intersections |
| 16–25 | [Products and independent lines](index/powers.md) | Product formula, top-degree vanishing, localized Lefschetz rule and finite realization |
| 26–34 | [Local vanishing and Hilbert tests](index/null.md) | Small motion of twists, Hypothesis 3.1.5 |
| 35–40 | [Hecke zeros](index/hecke.md) | One-sided estimates over specified number fields |

Chapters 1–3 work backwards from a sign inequality to some of its geometric inputs. Chapter 4 stands alone. The [source map](index/README.md) lists the two branches of the original theorem and the parts still to reconstruct.

## Build and contribute

The complete LaTeX source for this draft is in [paper/](paper/main.tex). With [Tectonic](https://tectonic-typesetting.github.io/) installed, run the following from the repository root.

```sh
cd paper
tectonic main.tex
```

The result is `paper/main.pdf`. For a correction, a missing proof or a source comparison, see [CONTRIBUTING.md](CONTRIBUTING.md). Small, independently checkable contributions are welcome.

## Credit and related work

The original mathematical arguments and Lean development belong to the anonymous authors and contributors of [`constantterm/gln`, revision `9924a353b78b`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/README.md). This independent project used OpenAI Codex to trace dependencies, reconstruct arguments and draft the exposition. The separation proof in §1.4 and the organization of the residue argument in §4.1 are expository alternatives to be checked.

Joseph M. Shunia's [*The anonymous proof of the Grand Riemann hypothesis*](https://hexagonmath.org/pdf/2612.11294v1#page=3) gives a complementary account, especially §§1.3 and 6. Andrew Sutherland's [independent verification record](https://math.mit.edu/~drew/gln/) concerns the original Lean files. It does not certify these notes.

[Apache License 2.0](LICENSE) · [Attribution and changes](NOTICE) · [How to cite this draft](CITATION.cff)
