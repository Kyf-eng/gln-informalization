# Hilbert tests and local vanishing

Paths relative to GaussianModel/ at 9924a353b78b2920c20fdf585ae0e302d6206451. C abbreviates AllRanks/Complexes and M abbreviates Ramanujan/Module. The text is paper/null.tex and null/*.tex.

| Text | Source | Role |
|---|---|---|
| nu:start, nu:delta | M/LargeCoefficients.lean, M/Large/{AlgebraOverProjectiveSpace,Hypercohomology,Category,Koszul}.lean | BigLength, Axes, Large and twist convention |
| nu:control | M/Large/Size.lean | first, finiteSupportSum, controlled, exists_cohomologyLength_le_sum. Alternative proof by squaring a coordinate map on an extension |
| nu:poly | C/{NullityRules,HilbertPolynomialAction}.lean | exists_unipotent and nilpotent logarithms |
| nu:tests, nu:push | C/{Defs,NullityRules}.lean | nullOn, X_mul_mem_nullOn and AxesMap.rename_mem_nullOn |
| nu:dev | C/Devissage.lean | mem_nullOn_mul via slicing and heart factorization. The separate small motion input is eventually_standard |
| nu:coords, nu:rules | C/{ProjectiveModels,ReesAlgebra,NullClasses}.lean | full filtration, eventually fine systems, one_mem_nullOn, mem_nullOn_add, mul_mem_nullOn and Hom.map_mem_null |
| nu:sheaf | C/{RegularityCriteria,NullClasses}.lean, AllRanks/LefschetzLift/Defs.lean | Sheaf.hilbert_complex, chi_null, filtered Koszul proof of goodness |

All tests are taken modulo zero length. In particular the finite-support condition in the cohomological direction is retained. Nullity of a numerical class in top degree and the localized Lefschetz rule are separate assertions.
