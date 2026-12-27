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

## Formal statements

The [Challenge](Challenge.lean) states ten results independently of the proof library. Its placeholders are intentional. The [Solution](Solution.lean) imports the proofs and prints their dependencies. The ten statements cover several formulations of the same results.

| Declaration | Content |
|---|---|
| `Book.proper_book` | For at least three spines the displayed palette eventually wins, and every larger palette loses for every page count. Guesses are palette elements. |
| `Book.book_formula` | The eventual maximum is the explicit sum in the natural-number encoding of guesses. |
| `Book.book_value` | The same eventual maximum is expressed by the recurrence for C. |
| `Book.obstruction_lower` | Every proper deficient family costs at least C, counting both tuples and distinct colors. |
| `Book.book_sizes` | At this cost the family has exactly M tuples and the square of the spine count in distinct colors. |
| `Book.book_shape` | Optimality is equivalent to the disjoint cube and extra layer conditions, including reuse of a color outside the layer support. |
| `Book.book_nested` | The extra layer of a proper minimizer decomposes recursively. |
| `Book.book_no_box` | A proper minimizer cannot equal the product of its coordinate projections. |
| `Book.Iso.nested` | Even allowing repeated entries, a deficient family of size M in dimension at least two admits the recursive decomposition. |
| `VisibleGame.main_result` | The uniform upper bound and eventual equality hold when a spine sees only the other spines and the pages. |

The new results concern the proper game and the structure of the minimizers. A deficient family has more tuples than the total number of distinct views obtained by deleting one coordinate at a time. It is proper if each tuple has distinct entries. Write $M_k=1+\sum_{j=1}^k j^j$ and $C_k=M_k+k^2$. The [paper](paper/BookHats.pdf) gives the mathematical context, including the ordinary game of [He, Ido and Przybocki](https://doi.org/10.37236/10098), the [proper game](https://arxiv.org/abs/2603.04909v3), and the [projection inequality](https://doi.org/10.1007/s00454-018-9975-2). See [formalization.yaml](formalization.yaml) for attribution and scope.

## Reproduce the results

The main branch uses Lean and Mathlib 4.37.1. With Elan and Git installed, run these commands at the repository root.

```sh
lake exe cache get
lake build
lake env lean Audit.lean
lake env lean Solution.lean
```

The [Lean 4.24.0 snapshot](https://github.com/jacobalansussman/book-hats/tree/lean-4.24.0) preserves the version in Appendix B, including its replay driver and reproduction instructions. The [verification transcript](logs/rebuild-4.24.0.txt) records the axiom audit, replay of 1,634 safe declarations across 38 modules and separate check of the neighbor-only formulation of the game. The recorded build used pinned, cached dependencies and a fresh output directory.

For the numerical checks, use Python 3.10 or newer with assertions enabled and a C++17 compiler. To rebuild the manuscript, use pdfLaTeX.

```sh
sh checks/check.sh
python3 checks/recompute.py | diff -u logs/recompute.txt -
sh paper/build.sh
```

## Authorship and license

Jacob Sussman initiated and directed the project. OpenAI’s ChatGPT generated the proof arguments, Lean formalization, computational checks and manuscript. Appendix B describes the verification scope.

The entire repository, including the manuscript, is distributed under the [Apache License 2.0](LICENSE).
