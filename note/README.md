# Nine covering bounds from hyperplane sections in PG(7,4)

> **Historical note.** The [consolidated paper](../paper/Covering-Bounds.pdf) replaces the six-set bound at 80 points with 11,584. All eight lists here are current. The new sum uses our [1,614-block design](../sections/certificates/79,22,5,5=1614.txt).

Research supplement v2, 20 December 2026. The note gives eight direct upper bounds and one derived bound. Two seven-set designs (79 and 80 points) were released earlier. The 78-point seven-set design now uses 33,495 blocks, replacing the 33,514-block draft. Section 5 proves a restricted minimum in eight cases. No global optimality, priority, acceptance or external review is claimed.

## Check the claims

Use Python 3.10 or later and g++ with C++17 on Linux or WSL. No third-party Python packages, downloads or access to the private repository are required. From the extracted directory run

    python3 test_packing.py
    python3 verify.py

The first command checks the grouping minima in a few seconds. The second command compiles a temporary binary, tests it on complete and intentionally incomplete examples at both strengths, checks the file hashes and then checks every design. Allow several minutes. The largest bit array takes about 379 MiB. The expected log is in verified.txt.

To check one file directly run

    g++ -std=c++17 -O3 -march=native check.cpp -o check
    ./check 79 23 6 < certificates/79,23,6,6=9970.txt

The output gives the block count, the number of required subsets and the number missing. Expected output for this example is 9970 277962685 0. Exit codes are 0 for a complete design, 1 for a gap and 2 for malformed block data. To reproduce the missing count of 3,516 after deleting the first block run

    tail -n +2 certificates/79,23,6,6=9970.txt | ./check 79 23 6

Files are named v,k,t,t=blocks.txt. Each line contains one block in strictly increasing order with labels 1 through v. The manifest records SHA-256 on the exact delivered bytes. Checkers treat the lists as data. The supplement verifies the certificates directly, independently of the search code. The search environment and raw experiment ledger are excluded.

## Reconstructing the grouping proof

The eight packing files have two integers per line. The first is the section weight. The second is a zero-based row number in the corresponding certificate. A row assigned to a section must contain it. Group sections sharing a row. These assignments attain the lower bound obtained by summing the weights and dividing by two.

The checker enumerates coefficient tuples (a,b,c,d) in lexicographic order with each entry in 0 through 15, using the binary polynomial representation modulo X^4+X+1. Keep nonconstant tuples whose first nonzero entry is the least representative in its multiplicative coset modulo GF(4)*. Concatenate the size 16, 20 and 24 sections in that order. For strength six keep only those through point 1. Point deletions and the proof of the exhaustive check appear in Section 5. The expected output is in packing-results.txt. No optimization software or numerical tolerance is needed.

As a negative test, change the first weight in a temporary copy of packing/78-7.txt to 2. The checker must reject the pair inequality.

## Sources

Observed on 20 December 2026. Recheck before any priority or publication statement.

- https://www.coveringrepository.com/systems.aspx?k=23&t=6&m=6
- https://www.coveringrepository.com/systems.aspx?k=24&t=7&m=7
- https://www.coveringrepository.com/systems.aspx?k=22&t=5&m=5
- https://github.com/danielkim-research/covering-designs/blob/aaf4eb2ac0c9bfdeb30e6822c14be82d294f8ef3/proof.md

Daniel M. Gordon, La Jolla Coverings Repository, version 1.2 (2026), copyright 2026 Daniel Gordon, https://doi.org/10.5281/zenodo.19735294 under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The historical local designs on 28, 29, 30 and 31 points with (k,t) = (23,6) were obtained via Covering Repository entries 186187, 186189, 186192 and 186194, relabelled onto the surviving large sections and combined with the new small-section packings. No endorsement or ownership of those ingredients is claimed.

In the original v2 PDF, the ninth bound was a direct sum. For six-sets avoiding point 80, take the 9,970-block file for 79 points. For those containing point 80, adjoin 80 to each block in the listed (79,22,5) design with 1,779 blocks. Its source is https://www.coveringrepository.com/download_system.aspx?id=247903. That ingredient and the earlier combined list are excluded. The reported check of this sum was performed separately. The eight included designs have 9,909,258,785 targets in total.

OpenAI Codex assisted with the mathematics, implementation, checks and writing. These programs run offline and make no submissions.
