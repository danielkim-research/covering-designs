# Splitting and extending hyperplane sections on 72–80 points

**Research supplement · 20 December 2026**

Twenty designs and one sum improve on the comparison entries below. Eighteen parameter sets are additional to our earlier eleven. Three replace earlier bounds at the same parameters. Multiple results share a construction, and several follow by deletion or adjoining a point. Counts of parameter sets should not be interpreted as counts of independent discoveries.

## Results

The Listed column records the Covering Repository entries observed on 20 December 2026. The last six-set comparison is from the earlier note on the same date. Lower block counts are better. These are constructive upper bounds. Priority, global optimality and external acceptance remain unconfirmed.

| Parameters | Listed | Blocks | Reduction | Construction |
|---|---:|---:|---:|---|
| C(72,21,4) | 309 | **307** | 0.65% | split |
| C(73,21,4) | 315 | **311** | 1.27% | split |
| C(74,21,4) | 322 | **316** | 1.86% | split |
| C(75,21,4) | 328 | **320** | 2.44% | split |
| C(76,21,4) | 341 | **329** | 3.52% | split |
| C(77,21,4) | 341 | **329** | 3.52% | split |
| C(78,21,4) | 414 | **407** | 1.69% | replace |
| C(78,22,4) | 341 | **329** | 3.52% | split |
| C(79,22,4) | 359 | **341** | 5.01% | color |
| C(80,22,4) | 392 | **341** | 13.01% | color |
| C(73,22,5) | 1,180 | **1,171** | 0.76% | split |
| C(74,22,5) | 1,213 | **1,196** | 1.40% | split |
| C(75,22,5) | 1,250 | **1,222** | 2.24% | split |
| C(76,22,5) | 1,288 | **1,249** | 3.03% | split |
| C(77,22,5) | 1,365 | **1,304** | 4.47% | split |
| C(78,22,5) | 1,365 | **1,304** | 4.47% | split |
| C(79,22,5) | 1,779 | **1,614** | 9.27% | replace |
| C(80,22,5) | 1,864 | **1,814** | 2.68% | replace |
| C(79,23,5) | 1,365 | **1,304** | 4.47% | split |
| C(80,23,5) | 1,464 | **1,365** | 6.76% | color |
| C(80,23,6) | 12,378 | **11,584** | 6.41% | sum |

The working counts of 1,629, 1,821 and 11,599 were replaced by 1,614, 1,814 and 11,584. The 11,749 bound in the public PDF is also superseded. The previous grouping minima apply only to their stated sections and rules.

## Reproduce and check

Use Python 3.10 or later and g++ with C++17 and 128-bit integers on Linux or WSL. Run from this directory.

    python3 replay.py

The program rebuilds the lists, matches their SHA-256 digests and checks them against the stored bytes. Two separately implemented algorithms each test 514,443,972 targets across 21 files. One marks colex ranks of all subsets found in each block. The other groups targets by a prefix and checks the remaining pairs with bit masks. Each checker also rejects each file with its first row removed, reproducing the exact missing counts in manifest.csv. The tests establish coverage and test sensitivity to a damaged file. They cannot establish priority or prove every block essential.

The certificates directory contains 20 direct lists. Each line holds one block of distinct labels numbered from 1. The derived directory contains the sum. The inputs directory contains the earlier 9,970-block component. Only the direct lists are candidates for separate submission, subject to a current table check. The scripts do not contact any server.

## Base sections

Take GF(4096) in the binary polynomial representation modulo X^12 + X^6 + X^4 + X + 1 and let g be the residue of X. The program checks that its powers run through all 4,095 nonzero words. The 78 points correspond to exponents j from 0 to 1,364 congruent to 0 or 7 modulo 35, in increasing order. For each d from 0 to 1,364, include j when the trace of g^(j+d) to GF(4) vanishes. This trace sums the powers with exponents 1, 4, 16, 64, 256 and 1,024.

These are hyperplane sections in PG(5,4). The trace pairing gives every linear functional and taking nonzero GF(4) scalars into account leaves 1,365 hyperplanes. Any five points span at most five vector dimensions, so they lie in a hyperplane. Direct enumeration yields 429 sections of size 14 and 936 of size 22. For four-sets keep only sections through the first point and delete that point. The result has 77 sections of size 13 and 264 of size 21. We call the smaller sections small and the others large.

## 1. Split a section across several blocks

Suppose t+1 host blocks contain their own assigned sections. For a further section A, let each host contain all of A except possibly a subset of A. If the t+1 omitted subsets are pairwise disjoint, every t-set in A lies inside a host. Otherwise that t-set would meet all t+1 disjoint subsets. One block is saved for each such group. Pairs whose full union fits need only one block.

For example, at (78,22,5), 61 groups each use six host blocks for seven small sections, leaving two singletons. The total is 936 + 61 × 6 + 2 = 1,304. At (77,21,4), 12 groups of six small sections use five blocks each, leaving five singletons. The total is 264 + 12 × 5 + 5 = 329. Under a rule allowing only disjoint groups of exactly this form and singletons, these two counts attain the maximum possible savings from the small sections by integer division.

Each split witness starts with the one-based labels deleted after forming the base. A blank line means no deletions. Subsequent lines give zero-based indices into the ordered small sections, followed by a vertical bar and hexadecimal masks for the host blocks. For multiple masks the first index is the split section and the others are its hosts. The first label is the low bit. The program checks each assignment, pairwise disjointness, and every index. Surviving points are relabelled consecutively. If one extra point is required, append it to every block. Remaining space is filled with the lowest missing labels.

## 2. Replace anchors and recover omitted blocks

Give the first one or two base points a distinct new partner each. Keep all large sections. For each large section meeting the anchors, form a second copy replacing each present anchor with its partner. Enlarge the small sections to include all anchors and partners.

The size-14 sections cover all triples. This can be checked by enumeration. Geometrically, a noncollinear triple spans a plane containing p selected points. The sum of sizes through it is 21p + 5(78 − p). It cannot equal 21 × 22 because 72 is not divisible by 16. For a collinear triple the sum through its line is at most 85 × 5 + 21 × 73, less than 85 × 22. The anchored four-set version inherits coverage of all pairs by small sections.

Before removing copies, any target with two or more special points (anchors or partners) is therefore covered by a small section. A target with one new point and otherwise ordinary points is covered by replacing that new point by its anchor and using the corresponding copy or enlarged small section. Old targets stay covered.

We then use spare room in the small blocks to omit 6, 15 and 7 copies respectively from the original 413, 1,629 and 1,821 designs. A greedy search added labels to cover remaining subsets, prioritizing those with few missing labels. The final proof of this extra reduction is exhaustive verification. The first witness line lists omitted zero-based copy indices in hyperplane order. Remaining lines supply the enlarged small blocks as decimal low and high 64-bit words.

## 3. Assign new labels by color

Allow one extra slot per large section and add two or three points. Assign each large section one of the new labels, and give each small section all of them. Targets with at least two new points are covered by the small sections. For a single new point we need all colors among the sections covering the old part, unless a small section already covers it.

In the original space the old part, including the fixed point in the four-set case, has four points. Their vector span lies in a codimension-two subspace. The five hyperplanes through that subspace form a line in the dual space. If none is small, their common section has size eight. Indeed the five hyperplanes through a codimension-two subspace with r selected points have size sum 78 + 4r = 110. Enumerating intersections of size eight between large sections thus finds the relevant common sections. A common section missing a color is assigned to a small host whose union fits. The matching uses distinct hosts and each receives every new label.

For reproducibility, the code takes three trace coordinates at offsets (1,2,3) for strength four and (1,2,5) for strength five. Normalize by the first nonzero coordinate and index the projective plane in lexicographic order. Three classes of seven points set the colors, merging the first and third classes for two labels. The zero vector has a separate default color. The exact classes appear in replay.py. The matching repairs 39, 65 and 354 common sections for (79,22,4), (80,22,4) and (80,23,5) without adding blocks.

## 4. Derive the six-set bound

The previous 9,970 blocks cover all six-sets avoiding point 80. Append point 80 to each of the new 1,614 blocks on 79 points to cover all six-sets containing 80. Hence C(80,23,6) ≤ 11,584.

## Attribution and data

The 78-point, 1,365-block five-set table entry and the 77-point, 341-block four-set entry credit Lina K. and Cassian Julian Renaud (AI, Claude Fable 5.2). The base point set is the cyclic model of Hill’s 78-cap described by [Calderbank and Kantor, Example FE3](https://doi.org/10.1112/blms/18.2.97). See the [consolidated manuscript](../paper/Covering-Bounds.pdf) for sources and the Baer subplane partition. The program generates the sections directly. Equivalence to other authors' lists has not been assessed. Daniel Kim initiated this research. OpenAI Codex developed the construction variants, searched, implemented the checks and drafted this supplement. The checks are internal to the project.

The 9,970-block component is from [the public note and its source credits](https://github.com/danielkim-research/covering-designs/tree/8ef02f161e80093530374a3eb191d3399d03fb1f/note). It uses historical local designs on 28–31 points from Daniel M. Gordon, [La Jolla Coverings Repository v1.2](https://doi.org/10.5281/zenodo.19735294), copyright 2026 Daniel Gordon, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), relabelled and combined. No endorsement is implied.

Comparison tables for [21,4](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4), [22,4](https://www.coveringrepository.com/systems.aspx?k=22&t=4&m=4), [22,5](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5), [23,5](https://www.coveringrepository.com/systems.aspx?k=23&t=5&m=5) and [23,6](https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6) may change.
