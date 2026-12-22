# Two coverings from a field of sixteen elements

A covering C(v,k,t) seeks as few k-element blocks as possible on a v-element set so that every t-element subset lies in a block.

## The point set and the sections

Write E = GF(16) using X⁴+X+1 and F = GF(4) inside E. Regard E⁴ as an eight-dimensional vector space over F. For each x in E take the five projective points represented by

    s(1,x,x²,x⁴),  s in E* / F*.

The first coordinate distinguishes the five scalar cosets, and the second divided by the first recovers x. These 80 points are distinct. Any seven span a vector space of dimension at most seven, so some hyperplane contains them.

Every F-linear functional is given by the relative trace of a dot product with a tuple (a,b,c,d) in E⁴. Indeed the trace z ↦ z+z⁴ has kernel F and a nonzero scalar multiple of its input cannot make it identically zero. This makes the map from tuples to functionals injective and the dimensions coincide. Nonzero functionals up to F* give (16⁴−1)/3 = 21,845 hyperplanes.

Membership of a point is equivalent to s(a+bx+cx²+dx⁴) belonging to F. For each x, a root contributes all five points and any other x contributes one. The polynomial is a constant plus a binary-linear map, so the number of roots is 0, 1, 2 or 4. Direct finite enumeration gives the following counts.

| Size | Sections | Replacement | Blocks |
|---|---:|---|---:|
| 16 | 8,105 | Drop 5 and pair the other 8,100 | 4,050 |
| 20 | 7,040 | Pad to 24 | 7,040 |
| 24 | 6,000 | Keep | 6,000 |
| 32 | 700 | Split each into 28 blocks | 19,600 |
| Total | 21,845 | | 36,690 |

The five constant polynomials up to F* give sections with fixed s. Their rank over F is at most five. The point vectors are sums of a fixed vector and a binary-linear image of the four-dimensional binary space E. Thus each section lies in at least (4³−1)/3 = 21 hyperplanes. Omitting just five cannot remove all witnesses.

For each remaining 16-section, put an edge to any other whose union has at most 24 points. A greedy matching followed by alternating paths finds 4,050 disjoint pairs. The supplied list shows the unions explicitly. The independent checker confirms directly that every required small section is contained in a block. No assertion about arbitrary matching instances is needed.

For a 32-section, split the ordered points in halves of 16. At least one half contains at most three elements of any given seven. Label its 16 positions by the eight binary triples repeated twice. Any three labels lie in an affine plane in the three-dimensional binary space, since the two difference vectors have a common nonzero orthogonal vector. Each plane selects eight positions. Add all 16 points of the opposite half. Seven nonzero normals, two offsets and two choices of half give 28 blocks. This proves coverage.

## A second bound at the same strength

Delete point 80. Direct enumeration shows that 280 of the 700 sections of size 32 contain it. Replace each of those sections by the following covering on its remaining 31 points. Split the 31 points into 15 and 16. For each of the first 13 blocks in local31.txt, all 16 points of the second group are present, and the eight selected points of the first group collectively cover all triples in the first group. The other 11 blocks contain all 15 points of the first group and cover all triples in the second with nine points per block. The script reduce79.py checks both statements. Every seven-set meets one group in at most three points, so one of these 24 blocks contains it.

For all other original blocks, delete point 80 if present and fill back to size 24. A seven-set avoiding 80 either retains an original witness or lies inside a section re-covered by the local construction. The count is 36,690 − 280 × (28 − 24) = 35,570. The local 24-block bound for C(31,24,7) already appears in the La Jolla tables. The small certificate here was generated independently by local search.

## Background

The induced covering method is in Gordon, Kuperberg and Patashnik, [New constructions for covering designs](https://arxiv.org/abs/math/9502238), section 4. For field reduction see [Lavrauw and Van de Voorde](https://arxiv.org/abs/1310.8522), section 2. The coordinate map also occurs in the proof of Lemma 2.2 of [Csajbók et al.](https://arxiv.org/abs/1906.10590) with q = 2, n = 4, r = 3. These certificates establish upper bounds. They do not establish priority or optimality.
