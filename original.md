# Original release · Two coverings of seven-element sets

**C(80, 24, 7) ≤ 36,690** and **C(79, 24, 7) ≤ 35,570**.

How many groups of 24 people suffice to put every possible group of seven together at least once? The two lists below give explicit schedules for 80 and 79 people. Each row is a group of 24. Fewer rows mean a stronger upper bound.

| Points | Block list | Seven-element sets checked | Missing | Earlier table entry | Fewer blocks |
|---:|---:|---:|---:|---:|---:|
| 80 | [36,690](blocks.txt) | 3,176,716,400 | 0 | [41,691](https://www.coveringrepository.com/history.aspx?id=117609) | 5,001 (12.00%) |
| 79 | [35,570](blocks79.txt) | 2,898,753,715 | 0 | [37,577](https://www.coveringrepository.com/history.aspx?id=117608) | 2,007 (5.34%) |

The comparisons use Dan M's entries dated 14 December 2026 in Giovanni Acerbi's Covering Repository, observed on 20 December 2026. The block lists establish upper bounds. Optimality, priority and acceptance by any external table remain open.

### Construction

The [mathematical argument](proof.md) starts with 80 points in a finite projective space. Every seven points lie together in a hyperplane. Pairing small sections and splitting large ones produces the first covering. Deleting point 80 lets us replace 280 of the largest sections with smaller local coverings, saving another 1,120 blocks for the second design.

The two lists use labels 1 through 80 and 1 through 79, respectively. For large files, use GitHub's **Raw** download or clone the repository.

### Exhaustive verification

Run from this directory using GCC with 128-bit integer support. No third-party libraries or network access are required. Run one check at a time to limit memory use.

```sh
g++ -O3 -std=c++17 verify.cpp -o verify
./verify 80 < blocks.txt
./verify 79 < blocks79.txt
```

Expected output

```
PASS 36690 blocks cover all 3176716400 seven-element sets.
PASS 35570 blocks cover all 2898753715 seven-element sets.
```

The verifier checks row size in the whitespace-delimited stream, label range, distinctness and counts. It enumerates each target by maximum element, the next five elements and a bit mask of possible minima. It does not use the geometric assumptions or the generation scripts.

### Rebuild in a fresh copy

Use Python 3.10 or newer. The first and third commands write the two lists in the working directory. The second performs a separate check using the hyperplane sections. The third verifies both small coverings supplied in local31.txt before reconstructing the second design. The last command checks byte-for-byte reproduction on Linux.

```sh
python3 design.py
python3 checkall.py blocks.txt
python3 reduce79.py
sha256sum -c SHA256SUMS
```

### Attribution and scope

Daniel Kim ([@danielkim-research](https://github.com/danielkim-research)) initiated the project and requested a search for prior results. OpenAI Codex agents developed the constructions, generated the block lists, ran the checks and prepared the documentation. The computational checks here are reproducible. This release has not undergone external peer review.

See [proof.md](proof.md#background) for prior work on induced coverings, field reduction and the coordinate map. Historical data are available in [Daniel Gordon's La Jolla Coverings Repository](https://dmgordon.org/covering-designs/). Please include a block list or a reproducible counterexample when reporting a stronger bound or a problem with a file.
