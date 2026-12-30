# Reading the Grand Riemann Hypothesis in Lean

**[简体中文](README.zh-CN.md) · [Write a proof with us](writing/README.md) · [8-page note](output/pdf/four-steps.pdf) · [258-page draft](output/pdf/GLn-v0.2.pdf) · [Review](review/README.md) · [Lean sources](index/README.md)**

We are turning selected parts of the anonymous `constantterm/gln` Lean development into mathematical papers. **Help write the next section.** If you know linear algebra, start with [a square-zero operator and two subspaces](writing/W01.md). Post your proof in [#13](https://github.com/Kyf-eng/gln-informalization/issues/13) in Chinese or English. For a longer project, [write the section on the rank factor](writing/W04.md) or [propose a missing step](CONTRIBUTING.md#write-a-new-argument).

## v0.3 candidate (open for review)

[18-page note: Recovering standard L-functions from zeros of partial Euler products](output/pdf/GLn-v0.3-candidate.pdf) · [Sources, scope and checks](paper/v03/README.md)

This separate pre-release examines recovery from one-sided zero data (Theorem 6) and completion of a conditional partial-product zero theorem (Theorem 8). The fixed-prime extension has its own period-exclusion hypothesis. The v0.2 book and its collaboration tasks remain available. No complete proof of GRH, independent human review, or new Lean verification is claimed.
## What is in v0.2

Can an isotropic class pair nontrivially with a second class that satisfies a weaker condition? One argument in the anonymous [`constantterm/gln` proof](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) excludes this by changing the polarization twelve times. [J. M. Shunia, Proposition 9.5](https://hexagonmath.org/pdf/2612.11294v1#page=30) uses five equal steps. **v0.2 proposes four unequal steps** for this one orthogonality test.

The difficulty is visible in a single coefficient. The second step can produce $\varepsilon^{-3}$ where a [source lemma](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/HodgeSign/ComplexClasses.lean#L35-L36) allows at most one in absolute value. Scale the entire test vector by $\varepsilon^3$. The mixed term now has exponent 11, every cost exponent is at least 12, and all inner coefficients meet the original bound. [Check the calculation and its limits](review/four-steps.md).

**Scope.** This is an open, AI-assisted reconstruction. The short note assumes a sign estimate and divisor presentations. The longer argument for partial Euler products takes numerical data on chains and an unramified Ramanujan bound as inputs in rank at least two. The full Grand Riemann Hypothesis remains outside this release. The new arguments have no independent human referee or Lean verification here.

## Help with one check

No Lean setup is needed. Pick an ID, follow its discussion link and leave a calculation, counterexample or the first step you could not justify. [All 12 questions and links to start a thread](review/README.md).

| ID | Start here | Question |
|---|---|---|
| [R09](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R09+in%3Atitle) | [Note, Lemma 5](paper/v02/scaling.tex) | Does the common scaling preserve both presentations and their outer bound? |
| [R10](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R10+in%3Atitle) | [Note, Proposition 6](paper/v02/certificate.tex) | Can any four increments beat the relative margin $1/5$ under these three cost bounds? |
| [R11](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R11+in%3Atitle) | [Book, Proposition 6.1.11](paper/tr/frame.tex#L88) | Does enlarging the fourth divisor preserve every earlier domination? |
| [R12](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+R12+in%3Atitle) | [Book, Theorem 7.2.11](paper/tr/partial.tex) | Where is the unramified Ramanujan bound used? |

A reader has already helped improve the draft. Chapter 5 develops two checks by [@itzikgolo](https://github.com/itzikgolo) on the [numerical kernel](https://github.com/Kyf-eng/gln-informalization/issues/3#issuecomment-8202081612) and [a sharp finite replication bound](https://github.com/Kyf-eng/gln-informalization/issues/4#issuecomment-8202080428). Both comments disclose ChatGPT assistance. [See what changed](index/feedback.md).

## Reading the book

Printed page numbers appear below. The viewer counts five extra front pages. The short note and Chapter 6 share their mathematical source files.

| Pages | Chapters | What to read |
|---|---|---|
| 1–40 | 1–4 | [Sign](index/sign.md), [powers](index/powers.md), [local tests](index/null.md) and [a Hecke zero criterion](index/hecke.md) from [v0.1](GLn-v0.1.pdf) |
| 41–42 | 5 | [Two checks from the discussion](paper/v02/feedback.tex) |
| 43–59 | 6 | [Four polarizations](paper/tr/polarisation.tex), [common scaling](paper/v02/scaling.tex), [the margin](paper/v02/certificate.tex) and the passage to two classes |
| 60–94 | 7 | [Moments and partial Euler products](index/transfer.md), including the conditional theorem on p. 93 |
| 95–187 | 8–10 | [Chains, charts and approximation](index/transfer.md), including the numerical input on p. 111 |
| 188–243 | 11 | [The class-valued generating series](index/series.md) |
| 244–252 | 12 | [The boundary argument](index/edge.md) and [the final deduction](paper/tr/assembly.tex) |

The [focused review](review/four-steps.md) covers the short argument. The remaining chapters are open for mathematical review. [Report a possible gap](https://github.com/Kyf-eng/gln-informalization/issues/new/choose).

## Reproduce the checks or build the papers

Run the following from the repository root. The scalar checks use Python 3.9+ and its standard library. Compilation uses [Tectonic](https://tectonic-typesetting.github.io/).

```sh
python checks/check.py
cd paper
tectonic four-steps.tex
tectonic GLn-v0.2.tex
```

These commands build PDFs under `paper/`. The release copies are under [output/pdf](output/pdf/). The older `paper/main.tex` builds v0.1. See the [check guide](checks/README.md) for what the script can establish and [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose a fix.

## Credit

The original mathematical development belongs to the anonymous contributors to [`constantterm/gln` at `9924a353b78b`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). This independent project used OpenAI Codex to trace dependencies, reconstruct proofs and check selected steps. The unequal increments, common scaling and margin analysis are additions to this exposition. [Andrew Sutherland's verification materials](https://math.mit.edu/~drew/gln/) concern the upstream Lean project. They do not certify the reconstruction.

[Apache License 2.0](LICENSE) · [Attribution and changes](NOTICE) · [Citation](CITATION.cff) · [Version notes](CHANGELOG.md)
