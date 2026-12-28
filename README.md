# Prescribed prime powers missed by first-order parity observations of rational Collatz cycles

**MoZiling8 · Research preprint · v1.0.0 · December 28, 2026**

[English paper](paper/missed-primes.pdf) · [Download PDF](https://github.com/MoZiling8/collatz-missed-primes/releases/download/v1.0.0/missed-primes.pdf) · [LaTeX](paper/missed-primes.tex) · [Release](https://github.com/MoZiling8/collatz-missed-primes/releases/tag/v1.0.0) · [中文首页](README.zh-CN.md) · [中文证明](paper/zh-CN.md)

Can one predict a finite list of primes from which the readings must recover at least one factor? Even if every prime on the list occurs to a high power in the cycle denominator, all of them can disappear at once.

## Main results

Write $`Q`$ for the denominator of each entry, $`Q_0`$ for the denominator of their sum, and $`Q_1`$ for the least common denominator after adding every sum selected by one shifted parity bit. For any nonempty finite set of primes $`p\ge5`$ with positive integer thresholds $`a_p`$, Theorem 1 gives primitive cycles of increasing period with fixed weight satisfying

$$
v_p(Q)\ge a_p,\qquad v_p(Q_1)=0\quad\text{for every prescribed }p,\qquad Q_0\to\infty.
$$

Theorem 2 realizes each exact exponent at 5 with the period, weight and reduction factor all prime to 5. A separate construction works at any one prime at least 5 with an arbitrary lower threshold and no cancellation at that prime.

The [published example at length 465](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/examples.md) already loses one factor of 5. The checks here include loss of 25 at length 32,552 and simultaneous loss of 5 and 7 at length 2,968,560.

The unrestricted [single-tag question FC6](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/guides/integer-single-tag.md) and the Collatz conjecture remain open in this work.

## Reproduction and review

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

[Instructions](REPRODUCE.md) · [Proof guide](docs/review.md) · [BibTeX](references.bib) · [File hashes](SHA256SUMS.txt)

MoZiling8 proposed the research direction and requested checks and publication. OpenAI Codex (GPT-6) developed the proofs, computed examples and wrote the text. The work is primarily AI-generated. No independent human verification, peer review or formal verification is claimed. See the [contribution statement](docs/provenance.md).
