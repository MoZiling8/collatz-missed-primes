# Reading the proof

[Paper](../paper/missed-primes.pdf) · [Source](../paper/missed-primes.tex) · [Exact checks](../REPRODUCE.md)

## Four places to check

1. Follow the two directions of equation (1) separately. The inverse weights determine how much cancels in the cycle fraction. Forward weights determine the loss shared by the readings.
2. In Lemma 3 a shift can cross a block boundary. Fixing the within-block offset first accounts for that carry. In Lemma 4 the resultant is taken at one nontrivial order with nonzero selector value. Its estimate needs no coprimality between the selected cyclotomic factor and the remaining factors.
3. In Theorem 1 the forward congruences use precision e, but the inverse sum needs one extra digit. Lemma 5 supplies both moments needed for that step. The resulting valuations are bounded below by the prescribed thresholds and can exceed them.
4. In Lemma 6 the valuation budget for two indicators is shared across all brackets. Even at order four the target digit sum exceeds the available bound by at least p minus one. The inverse character survives by a unique exponent. The choice of generator matters.

The [FC6 example](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/examples.md) and the [shift-rank constraint](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/guides/integer-hidden-rank.md) are starting points. The proofs use standard projective difference sets and digit sums. See the references in the paper. The constructions keep the total denominator unbounded and do not give a counterexample to FC6.
