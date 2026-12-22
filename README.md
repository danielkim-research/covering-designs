# Covering designs from two finite geometries

[Paper (PDF)](paper/Covering-Bounds.pdf) · [LaTeX source](paper/Covering-Bounds.tex) · [Index and SHA-256 hashes](bounds.csv) · [Verification results](multiplicity/results.csv) · [Scope of the review](REVIEW.md)

How many groups of size *k* suffice to contain every *t*-element subset of *v* points? We give **29 explicit upper bounds** on 72–80 points. Each count is below the corresponding Covering Repository entry observed on 20 December 2026. The table can change, and external acceptance and priority remain open.

For example, **341 groups of 22 cover every four-element subset of 80 points**, down from 392 in the comparison table. The seven-set construction on 80 points saves 5,001 blocks. The constructions share ingredients, and some bounds follow directly from others.

## Reproduce the results

From the root of a clean checkout on Linux or WSL, with Python 3.10+ and g++ supporting C++17 and 128-bit integers, run

```sh
python3 verify_all.py
```

Allow several minutes. The largest bit array takes about 379 MiB. No network access or third-party Python packages are needed. The checkers examined **10,423,702,757 targets** across the 29 lists. Every one of the 177,897 blocks covers at least 91 targets that no other block in its list covers. Each list is inclusion-minimal. Smaller coverings may exist.

- [Grouping sections in PG(7,4)](note/) gives eight direct designs and exact minima for a restricted grouping problem.
- [Splitting and extending sections of Hill’s cap](sections/) gives twenty designs, including two lifts. A further sum gives **11,584** for C(80,23,6), superseding the earlier 11,749.
- [Counting multiplicities](multiplicity/) checks coverage and the effect of removing each block without using the geometry.

## Block lists

Click a bound for its complete list, one block per line with labels starting at 1. The comparison counts link to the live tables. Reductions use the dated counts shown here.

| C(v,k,t) | Listed 20 Dec 2026 | Bound | Blocks saved | Reduction | Method |
|---|---:|---:|---:|---:|---|
| (72,21,4) | [309](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4) | [**307**](sections/certificates/72,21,4,4=307.txt) | 2 | 0.65% | split |
| (73,21,4) | [315](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4) | [**311**](sections/certificates/73,21,4,4=311.txt) | 4 | 1.27% | split |
| (74,21,4) | [322](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4) | [**316**](sections/certificates/74,21,4,4=316.txt) | 6 | 1.86% | split |
| (75,21,4) | [328](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4) | [**320**](sections/certificates/75,21,4,4=320.txt) | 8 | 2.44% | split |
| (76,21,4) | [341](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4) | [**329**](sections/certificates/76,21,4,4=329.txt) | 12 | 3.52% | split |
| (77,21,4) | [341](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4) | [**329**](sections/certificates/77,21,4,4=329.txt) | 12 | 3.52% | split |
| (78,21,4) | [414](https://www.coveringrepository.com/systems.aspx?k=21&t=4&m=4) | [**407**](sections/certificates/78,21,4,4=407.txt) | 7 | 1.69% | replace |
| (78,22,4) | [341](https://www.coveringrepository.com/systems.aspx?k=22&t=4&m=4) | [**329**](sections/certificates/78,22,4,4=329.txt) | 12 | 3.52% | lift |
| (79,22,4) | [359](https://www.coveringrepository.com/systems.aspx?k=22&t=4&m=4) | [**341**](sections/certificates/79,22,4,4=341.txt) | 18 | 5.01% | color |
| (80,22,4) | [392](https://www.coveringrepository.com/systems.aspx?k=22&t=4&m=4) | [**341**](sections/certificates/80,22,4,4=341.txt) | 51 | 13.01% | color |
| (73,22,5) | [1,180](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,171**](sections/certificates/73,22,5,5=1171.txt) | 9 | 0.76% | split |
| (74,22,5) | [1,213](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,196**](sections/certificates/74,22,5,5=1196.txt) | 17 | 1.40% | split |
| (75,22,5) | [1,250](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,222**](sections/certificates/75,22,5,5=1222.txt) | 28 | 2.24% | split |
| (76,22,5) | [1,288](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,249**](sections/certificates/76,22,5,5=1249.txt) | 39 | 3.03% | split |
| (77,22,5) | [1,365](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,304**](sections/certificates/77,22,5,5=1304.txt) | 61 | 4.47% | split |
| (78,22,5) | [1,365](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,304**](sections/certificates/78,22,5,5=1304.txt) | 61 | 4.47% | split |
| (79,22,5) | [1,779](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,614**](sections/certificates/79,22,5,5=1614.txt) | 165 | 9.27% | replace |
| (80,22,5) | [1,864](https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5) | [**1,814**](sections/certificates/80,22,5,5=1814.txt) | 50 | 2.68% | replace |
| (79,23,5) | [1,365](https://www.coveringrepository.com/systems.aspx?k=23&t=5&m=5) | [**1,304**](sections/certificates/79,23,5,5=1304.txt) | 61 | 4.47% | lift |
| (80,23,5) | [1,464](https://www.coveringrepository.com/systems.aspx?k=23&t=5&m=5) | [**1,365**](sections/certificates/80,23,5,5=1365.txt) | 99 | 6.76% | color |
| (75,23,6) | [7,633](https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6) | [**7,485**](note/certificates/75,23,6,6=7485.txt) | 148 | 1.94% | group |
| (76,23,6) | [8,267](https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6) | [**8,195**](note/certificates/76,23,6,6=8195.txt) | 72 | 0.87% | group |
| (77,23,6) | [8,957](https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6) | [**8,590**](note/certificates/77,23,6,6=8590.txt) | 367 | 4.10% | group |
| (78,23,6) | [10,210](https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6) | [**9,445**](note/certificates/78,23,6,6=9445.txt) | 765 | 7.49% | group |
| (79,23,6) | [11,366](https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6) | [**9,970**](note/certificates/79,23,6,6=9970.txt) | 1,396 | 12.28% | group |
| (80,23,6) | [12,378](https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6) | [**11,584**](sections/derived/80,23,6,6=11584.txt) | 794 | 6.41% | sum |
| (78,24,7) | [33,862](https://www.coveringrepository.com/systems.aspx?k=24&t=7&m=7) | [**33,495**](note/certificates/78,24,7,7=33495.txt) | 367 | 1.08% | group |
| (79,24,7) | [37,577](https://www.coveringrepository.com/systems.aspx?k=24&t=7&m=7) | [**35,570**](note/certificates/79,24,7,7=35570.txt) | 2,007 | 5.34% | group |
| (80,24,7) | [41,691](https://www.coveringrepository.com/systems.aspx?k=24&t=7&m=7) | [**36,690**](note/certificates/80,24,7,7=36690.txt) | 5,001 | 12.00% | group |

## Sources and contributions

Daniel Kim initiated and directed the project. OpenAI Codex agents developed the constructions, implemented and ran the checks, performed an internal review and drafted the manuscript. See the [paper](paper/Covering-Bounds.pdf) for prior work and the [local component credits](note/README.md) for historical inputs from Daniel M. Gordon’s [La Jolla Coverings Repository](https://doi.org/10.5281/zenodo.19735294), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), relabelled and combined here.

The [original release](original.md) includes generation instructions for the two initial seven-set designs. The [earlier research note](note/Covering-Designs-Note-v2.pdf) remains available for reference.
