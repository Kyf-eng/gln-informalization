# Recovering standard L-functions from zeros of partial Euler products

**v0.3 research candidate (18 pages, 30 December 2026).** The [PDF](../../output/pdf/GLn-v0.3-candidate.pdf) and [LaTeX entry point](standard.tex) are the unchanged local candidate, now open for review as a pre-release. This is a separate note; the v0.2 book and short note are preserved.

## Reading paths

- **Completion (Theorem 8, pp. 9–11):** conditional on the partial-product assertion (19), derive the critical-line statement and pole multiplicities for unitary isobaric sums and a common real twist. The [actual v0.2 inputs](published.tex) include numerical chain data and unramified Ramanujan for the higher-rank direct route, and separate rank-one Hecke inputs.
- **Inverse problem (Theorem 6, pp. 6–8):** recovery of scalar standard functions from zeros and multiplicities in short intervals, with quantitative error bounds. This argument uses classical analytic inputs, not the critical-line assertion. It does not recover individual labels at split primes.
- **Fixed-prime argument (pp. 11–16):** the stronger critical-line deductions require Hypothesis 9 (period exclusion). Proposition 11 gives a separate local parameter restriction.

## Reproduce and review

From this directory, with Tectonic and Python 3.10+ available:

```sh
tectonic --untrusted standard.tex
python check.py
python check.py --pdf ../../output/pdf/GLn-v0.3-candidate.pdf
python check_window.py
```

The PDF inspection requires pypdf; the independent numerical experiment requires NumPy. Finite and floating-point tests are not proofs of analytic continuation, zero completeness, or RH. The prepared PDF has SHA-256 `f32d3b1b49ae74f3f71b6c28e1d32df7cfaea92d5d23f0d304a16d2f2df0b751`.

Three AI-assisted mathematical reviews preceded the local revisions; no human referee or new Lean verification is claimed. The principal review priorities are the one-sided short-interval formula and related literature (Theorem 6), and the compatibility of Hypothesis 9 with the fixed prime pair and the geometric construction. See the [Lean comparison](lean-map.md), [references](sources.tex), [NOTICE](NOTICE) and [Apache-2.0 license](LICENSE). The mathematical source is the anonymous contributors to [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). This note does not establish the upstream assumptions, the full standard-and-pairs assertion, or priority. AI assistance is disclosed; corrections and independent checks are welcome.
