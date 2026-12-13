# Six biased coins and the range of dice sums

[Paper (PDF)](proof.pdf) · [LaTeX source](proof.tex) · [Verification script](verify.py)

For six independent coins, consider the seven probabilities of getting 0 to 6
heads. Raising each coin's probability of heads from $1/2$ to $4/7$ reduces
the range of these probabilities from $19/64$ to $4833/16807$. This disproves
[Conjecture 1.2](https://www.cs.umd.edu/~gasarch/REU/diceapprox.pdf#page=3)
in *Approximate Fair Loaded Dice* by Berlanga, Gasarch and Tian.

## Verification

Run the following command in this directory with [uv](https://docs.astral.sh/uv/).
The script uses only the Python 3.15 standard library.

```sh
uv run verify.py
```

The script enumerates all 64 sequences of heads and tails, weights each sequence
under both loadings and checks that $4833/16807 < 19/64$ using exact fractions.

## Build

Run `tectonic proof.tex` in this directory to rebuild the PDF.

OpenAI Codex generated the proof, manuscript and verification script.
