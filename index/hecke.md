# Rank-one prime estimate and Hecke zeros

Paths below are relative to GaussianModel/Foundations in constantterm/gln at 9924a353b78b2920c20fdf585ae0e302d6206451. The labels in paper/hecke.tex identify stable targets.

| Label | Source | Correspondence |
| --- | --- | --- |
| hk:W | Hecke/Defs.lean 12–15, Challenge.lean 13814–13860 at repository root | W(K), negative logarithm of idèle norm, uniformizer and level |
| hk:fromflow | Defs/Code.lean 41–48, Theta/WeilInequality.lean 9ff., Theta/Main.lean 46ff. | weighted autocorrelation and passage through a flow quotient |
| hk:residue, hk:transform | Hecke/WeilInequality.lean 9–112 | degree-one series, positive remainder, Mellin transform |
| hk:landau, hk:sign | Hecke/WeilInequality.lean 113–end, Hecke/RealZeros.lean 15–35 | real abscissa and the sign of a finite Fourier projection |
| hk:criterion | Hecke/Frobenius.lean 47–end, Hecke/RealZeros.lean 36–end | passage from cyclic subgroups to every subfield |
| hk:root | Hecke/Zeta.lean 33, 53, Hecke/Main.lean 18–25, Assembly/CriticalLine.lean, RiemannHypothesisAndCodes.lean 9–15 | finite and completed assertions, including ordinary RH |

**Scope.** The implication from the quotient estimates is proved here. The construction of the estimates is separate. Classical inputs include Hecke continuation, functional equation and global abelian reciprocity. The maximum taken over intermediate zeta functions and the omission of ramified primes at the start are expository shortcuts. The rational case does not require passage to other fields. No assumption about arbitrary nonabelian Artin functions is made.
