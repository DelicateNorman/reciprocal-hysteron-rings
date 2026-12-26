# Checks and limitations

## Model and scope

The sources on page 11 of the note were checked against the original papers, including the supplement for the small-system table. The observable is the total number of physical ones at the high field in a periodically driven separated-threshold relay model. Reciprocal positive shifts inhibit neighboring switches on the way up and also in the complementary coordinates on the way down. There is no claim about thermal activation, overlapping thresholds, relaxation by avalanches, arbitrary histories or a Hamiltonian spin model.

The literature and Physics Commons searches considered interacting hysterons, return point memory, multicycles and subharmonic responses. PC-1866 concerns persistent strain memories and PC-90571 a periodically driven quantum spin correlation. We found no exact match. A search cannot establish priority.

## Independent checks

1. The local tests enumerate 9,216 encoded site visits and 36 further visits from negative saturation. They test the left limit at every earlier adjacent event. Testing only the threshold at the proposed firing time would miss a premature switch. The minimum gap of four exceeds the worst combined comparison change of three.
2. A direct current-minimum sweep and a precompiled list of all possible negative events agree on all 5,460 typed bit strings through six cells, including one-cell seams. The chain tests cover 510 words. A separate random comparison covers 1,600 half-sweeps without cell structure.
3. Direct replay from physical saturation verifies the triangular readout on 32 sizes. The first full-state return from an encoded start is checked separately. Every encoding is tested at cell counts 1, 2, 4 and 8 for the one-inversion family.
4. A third implementation in physical coordinates checks 400 independently perturbed instances and the two reversal counts over three full sample repeats. It imports neither the other replay engines nor their encoding functions.
5. On six examples the signed paths for every nonzero shift modulo the period and both signs give one rational velocity per ring. The odd ring is duplicated before the parity change. Both copies of a site are updated in one layer. The exclusion of adjacent swaps, the common velocity and the packing inequality for arbitrary words are analytic steps requiring independent review.
6. Eighteen rejected inputs cover altered local templates, bad weights, zeros, cross-site ties, invalid types, malformed bits, early and late returns, including a proper multiple of the period.

## Limits

Exhaustive checks over local neighborhoods prove only the proposed timing identities in conjunction with the locality argument. Random comparisons do not bound the largest period. No solver timeout or failure to synthesize a shorter cell is used as an impossibility proof. The single-defect argument imposes extra threshold inequalities. The chain transient example starts at a prescribed low code. The open question requires preparation from saturation.
