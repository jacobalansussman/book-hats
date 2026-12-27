# Proper hat guessing on book graphs

**Jacob Sussman** · [Read the paper](paper/BookHats.pdf) · [LaTeX](paper/BookHats.tex) · [Source archive](paper/BookHats-source.zip)

In the proper hat game, adjacent players wear different colors. Everyone guesses simultaneously, and a single correct guess wins. A book graph has a clique of $k$ spines and $n$ independent pages, each adjacent to every spine.

For fixed $k\ge 3$ and sufficiently many pages, the largest winning palette has size

$$1+k^2+\sum_{j=1}^{k} j^j.$$

The same expression is an upper bound for every page count. Every minimum obstruction consists of a cube with disjoint coordinate palettes and one more layer that reuses a cube color. In particular, a Cartesian box cannot be optimal. Determining the first page count at which the formula holds remains open.

With two spines, six pages give exactly eight colors. At seven, eight and nine pages the respective upper bounds are nine, ten and ten. These four cases contradict [Zhai’s Conjecture 9.1](https://arxiv.org/pdf/2607.25274v3#page=15). The two-spine results have a counting proof and separate executable checks.

## What Lean verifies

| Paper | Lean declarations |
|---|---|
| Theorem 1.1, eventual value and uniform upper bound | [Book.proper_book](Book/Verified.lean), [VisibleGame.main_result](CompareGame.lean) |
| Theorem 1.2, sizes, characterization and recursive structure | [Book.book_sizes and Book.book_shape](Book/Verified.lean), [Book.Iso.nested](Book/Exact.lean) |
| Corollary 1.3, exclusion of Cartesian boxes | [Book.book_no_box](Book/Verified.lean) |
| Theorem 1.4, two spines | Outside Lean. See [Section 7](paper/BookHats.pdf#page=8), [matching checks](checks/finite.py) and [component checks](checks/components.cpp). |

## Reproduce the results

This snapshot contains the Lean 4.24.0 and Mathlib v4.24.0 sources discussed in Appendix B. With Elan and Git installed, run the following commands at the repository root.

```sh
lake exe cache get
lake build Book
lake env lean Audit.lean
lake env lean -s 65536 --run Replay.lean
lake env lean CompareGame.lean
```

The [verification transcript](logs/rebuild-4.24.0.txt) records the axiom audit, replay of 1,634 safe declarations across 38 modules and separate check of the neighbor-only formulation of the game. The recorded build used pinned, cached dependencies and a fresh output directory.

For the numerical checks, use Python 3.10 or newer with assertions enabled and a C++17 compiler. To rebuild the manuscript, use pdfLaTeX.

```sh
sh checks/check.sh
python3 checks/recompute.py | diff -u logs/recompute.txt -
sh paper/build.sh
```

## Authorship and license

Jacob Sussman initiated and directed the project. OpenAI’s ChatGPT generated the proof arguments, Lean formalization, computational checks and manuscript. Appendix B describes the verification scope.

The entire repository, including the manuscript, is distributed under the [Apache License 2.0](LICENSE).
