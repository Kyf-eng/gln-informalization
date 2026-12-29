# Products and independent lines

All paths are under GaussianModel/AllRanks at 9924a353b78b2920c20fdf585ae0e302d6206451. The manuscript is paper/powers.tex with three parts.

| Text | Source | Content |
|---|---|---|
| pw:mcm | Toric/McMullenValuation.lean, Families/EulerCharacteristic.lean | two-piece cut, logarithms of translations, spanning by Chern characters |
| pw:torus | Families/PolytopeSlices.lean, EulerCharacteristic.lean | slices, torusChi_chernCharacter, torusChi_fibre |
| pw:segs, pw:koszul | Families/Defs.lean, FourierMotzkin.lean, Koszul.lean | ExactFrom.of_segments, mem_of_forall, exists_boundary, Koszul contraction |
| pw:fe | Families/Torus.lean, Sections.lean, SectionDimensions.lean | mem_of_rel_mem, exact_partly, exact_times, counts_times |
| pw:powers | HodgeSign/VarietyPowers.lean, HodgeSign/Variety.lean | line_mul_fibres, nonempty_power, exists_pow, hasPowers_of_range, hasPowers |
| pw:steady | ModeratePlaces/ShtukaField.lean, HodgeSign/ShtukaNumbers.lean | hasPowers_numbers and isSteady_of_seesChains |

The proof of the geometric criterion isolates requirements I–III. Their source proofs are Variety/Product.lean, Families/TopDegree.lean and LefschetzLift/Main.lean. The local ideal rules come from Complexes/NullClasses.lean and Complexes/NullityRules.lean. The realization on finite subsets of the exponent group is Variety/Shtukas.lean. This chapter supplies the deduction, the block filtration and exactness, not the proofs of those geometric requirements. The finite-dimensional linear programming and convex-union arguments replace the source elimination lemmas.
