# The class-valued generating series

All references use constantterm/gln commit `9924a353b78b2920c20fdf585ae0e302d6206451`. Paths are relative to GaussianModel/AllRanks. The section is supplied in paper/series.tex with parts under paper/series/. The target is Grand.Series.hasSeries in GeneratingSeries/Main.lean, under the hypotheses Grand.Limit.Setting n P. In the manuscript k is the actual number of columns. Lean usually uses k+1. For square tests k=r and n=r[E:Q].

| Part and label | Lean source and declarations | Scope |
|---|---|---|
| intro, sr:series | GeneratingSeries/Main.hasSeries; Zeros/GeneratingSeriesHypotheses | Target stated in tr:hasseries |
| poisson, sr:converse | GeneratingSeries/CosetProducts and PoissonConverse/{AtomicDistributions,FourierSeries,Main}.exists_atoms | Direct replacement by finite Fourier interpolation, retaining height exponents and both weight estimates |
| chartlabels, sr:thetalabel | Zeros/{LabelSpace,LabelSchwartzFunction,NearbyLabels,ExactCuts,BoundedLabels}, GeneratingSeries/Theta, Chart/Field/Defs | Near-identity cutoffs, test pullback, theta and leading label, polynomial jet norms |
| local, sr:slope through sr:move | GeneratingSeries/{Bracket,LocalPolynomialFactors,LocalPolynomials}, LabelsAndSlopes/{Slope,LevelChange,SharpChainTimes} | Cut polynomials, exact support, level refinement, last-column scaling |
| extension, sr:tensor | Limit/MultilinearExtension, GeneratingSeries/Expansion | Hermite proof replacing the source's separated Fourier expansion |
| extension, sr:spin | GeneratingSeries/{ArchimedeanParts,AtomAction,FiniteMatrixExtension} | Compatible test functional, finite coordinate changes, rational covariance |

The replacement proofs are expository reconstructions. The underlying theorem, algebra of cuts, chart constructions, refinement identities and proposed application belong to the anonymous authors and contributors of constantterm/gln. Geometric inputs are shared with the transfer chapter. See the stated frame properties in sr:labels, the basic cutoff and regularity statements in sr:local, and the precise slope applications in sr:slope.


| Specialized estimates | Sources | Argument |
|---|---|---|
| ends, sr:compare, sr:endprop, sr:fallscor | Chart/Product.{compare_balls,negligible_chart,negligible_ends,decays_blur}, Chart/Decay/{IntegralBasis,Fixed,ShortAtomMultiples,SmoothedBall,Thick,Product,Ends} | Direct test localization, finite-prime obstruction, saturation argument, Fourier positivity, Gaussian Poisson bound on late times |
| near, sr:near and sr:rapidW | Chart/{Tails,Decay/Dual,Divisors}, GeneratingSeries/{DistantCosetsShortAtoms,LatticeShortAtoms,PolynomialBounds,Estimates} | Near and distant atoms on both sides, finite probes, explicit determinant gain replacing a separate bound on Gaussian means |
| lift, sr:solves and sr:finite | GeneratingSeries/{Expansion.generic_keeps,FluxPolynomials,Schwartz,Closed} | Lift of all probe levels and partial sums, construction of the two Schwartz tests, inactive pairs, flux formula |
| tails, sr:regular through sr:negligible | Zeros/{AdmissibleFunction,Bounds,SparseCounting,CountingOverField,TwoBounds,ExactCuts,GeometricProgression.negligible_step}, GeneratingSeries/Closed | Both tails via full rank of concatenated integral field multiples, dual frame by transpose, weighted summability and first-column face criterion |
| flux, sr:totalflux and sr:allfinite | GeneratingSeries/{TotalFlux,FiniteMatrixExtension.Obeys,CocycleExtension,GeneralLinearGenerators} | Direct cutoff and plateau telescope, descent and cocycle propagation. Single-idèle comparison is isolated in sr:corner |
| twist, sr:partner through sr:twtelescope | GeneratingSeries/Twist/{FiniteIdeles,SharpBalls,TwistedBall,TwistedWeights,TotalTwistedFlux} | Fine-to-coarse map identified by maximal density, polynomial height comparison, construction of the transported exceptional weight |
| passage, sr:track through sr:closed | GeneratingSeries/Twist/{BallImage,IdeleImageAtoms,TwistedHalves,SlopeLabels,LocalProducts,Main}, GeneratingSeries/Closed | Shift and time anomaly, finite-cell lift comparison, sharp intercept and chart slope, closed pair and restricted identities. The increment calculation replaces change of variables by using the cumulative masses on the passage |
| faces, sr:raising through sr:faceF | GeneratingSeries/{Faces,Leibniz,HodgeChart,LevelRaising,Main} | Both faces as last-column level limits, torsion and determinant factors, Hodge slope, summable product rule, all parts of Grand.Zero.HasSeries |

The proof uses the common geometric theory of the transfer chapter. In particular the required identities are full-ball time reversal and Green triviality, tame cut and exceptional divisors, the slope and sheet formula, reflection and the prime fibre, and the tame lifting of explicit classes. These dependencies are separate from proving the hypothesis on the generating series. The ordinary mirror of the chain is used in the two Hodge functions, before any additional change of field coordinates. The infinite-level comparison of faces uses a limit over multiples, with the original symmetric window fixed.
