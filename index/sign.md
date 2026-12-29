# The quantitative sign theorem

Root for the paths here is GaussianModel/AllRanks. Source revision 9924a353b78b2920c20fdf585ae0e302d6206451. The module paper/sign.tex is split into five parts under paper/sign/.

| Part and label | Lean input or proof | Mathematical content |
| --- | --- | --- |
| statement, sg:sign | Toric/Defs.lean, Toric/Chow.lean, HodgeSign/Defs.lean | Numbers.Signed, Model, Power, HasPowers, IsSteady |
| generic, sg:members, sg:extL | HodgeSign/Nullity.lean, GenericMembers.lean, ClassRing.lean | local ideals, translates, Lefschetz for a general polytope |
| generic, sg:richcopies | HodgeSign/UniversalGenericFamily.lean, NumberBounds.lean | free lines and labels, generic vanishing, scalar fibres |
| strings, sg:ratio, sg:seed | HodgeSign/String.lean, especially HasString.mem_kernel and HasSeed.hasString | addition of ratios, detection at two, local string construction |
| primitive, sg:monomial, sg:negative | HodgeSign/ClassGroups.lean, NegativeSignClass.lean | product-cone argument and negative primitive square |
| correction, sg:ex1 to sg:ebbound | HodgeSign/BlowUpCycles.lean, BlowUp.lean, Lines.lean | exceptional classes, quantitative correction after adding two fibres |
| correction, conclusion | HodgeSign/Main02.lean, Problem.IsToric.sign, sign_equal, sign_free, signed | common threshold, replication of errors, passage to differences |
| application | HodgeSign/Variety.lean, HodgeSign/Shtukas.lean, HodgeSign/ShtukaNumbers.lean, ModeratePlaces/Main.lean | geometric production of powers and boundedness via chain tests |

The sign theorem is proved from the specified powers and boundedness hypotheses. The finite-dimensional separation argument replacing monomial induction and the signed averaging proof of the degree bound are expository alternatives. No classical Hodge conjecture, Hodge index theorem for an unspecified ring, or positivity of the desired pairing is assumed.
