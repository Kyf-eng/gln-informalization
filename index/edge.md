# Adjacent common zeros

The proof in paper/edge.tex uses constantterm/gln commit 9924a353b78b2920c20fdf585ae0e302d6206451. Paths below are relative to GaussianModel/AllRanks. The result corresponds to Grand.Edge.not_zeros, used in Grand.Cusp.ne_zero_on_edge. The manuscript uses r in place of the source rank n and m=r+1.

| Manuscript | Lean reference | Reconstruction |
|---|---|---|
| ed:theta through ed:lift | ThetaLift/{Defs,CuspDepth,ThetaGrowth,Poisson,Lift} | Lattice decay, Poisson transformation, domination and entireness for a balanced test |
| ed:orth | ThetaLift/{EisensteinOrthogonality,SingularTerms,CuspidalNonorthogonality,Lift}.IsSmall.lift_eq_zero | Group by proper rational column span. Derivatives of the kernel have a common growth exponent. This permits a direct rapidity proof on bounded determinant intervals in place of the source's iterative smoothing |
| ed:constant | ThetaLift/{SingularConstantTerms,LeviConstantTerms,TwoVariableTestFunctions,ConstantTermZetaIntegrals}.IsSmall.lift_of_zeros | Row-span orbits of the lower block, additive averages in classes of upper blocks, two extreme sections and the determinant decrement |
| ed:integral | ThetaLift/WhittakerSupport.{inverse_integral,eventually_narrow} | Integral matrix and first column of inverse imply the whole inverse is integral on spherical Whittaker support |
| ed:mode, ed:adjacent | ThetaLift/{WhittakerCoefficient,ZeroDifferences}.{hasSum_mode,whittaker_of_lift,exists_lift_ne,not_zeros} | Unipotent mode unfolds to a nonnegative kernel. Compact unipotent averaging and Whittaker support exclude a common pair of zeros |
| ed:edge | CuspForms/Main.ne_zero_on_edge | Partial product at the boundary through tr:divisibility and tr:dualop |

The square test version proved here is sufficient for the edge. In the lift one may choose all tests with finite level at finite places and Schwartz slices at infinity. Thus the proof needs no identification of a potentially larger abstract Bruhat class with this test space. This is the source's balanced theta method for the step for which the transfer chapter also describes the classical Jacquet–Shalika route.
