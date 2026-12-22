# Verification by parity and incidence multiplicity

This third checker reads only the explicit block lists and the manifest metadata. It uses no finite geometry or construction code. It was written within this project, so the computational cross-check is separate from external peer review.

## Reproduction

Use Python 3.10 or later and g++ with C++17 on Linux or WSL. From this directory run the following commands. Each root must contain its manifest.csv and certificates directory. The second root also has a derived directory.

    python3 test_small.py
    python3 verify.py ../note ../sections --jobs 2 --out rerun.csv
    diff results.csv rerun.csv

The Python driver checks SHA-256, the target total, the incidence sum, complete coverage, the exact number of private targets of the first row against the other checkers' deletion controls, and consistency of the per-block output. It requires 29 distinct parameter triples. The small tests compare the program against brute-force set containment, including incomplete coverings, and test rejection of invalid inputs.

To check any one design, compile and run, substituting its actual parameters and file path.

    g++ -std=c++17 -O3 -march=native parity.cpp -o parity
    ./parity 80 24 7 < ../note/certificates/80,24,7,7=36690.txt

Exit status 0 means complete, 1 means incomplete and 2 indicates invalid input. Use strictly increasing labels, one block per line. The code supports up to 80 points, 24 labels per block, strength 1 to 7, and at most 65,535 blocks.

## Why the check works

Partition labels by parity. Fix a possible number of odd labels in a target. Each target with that count corresponds to exactly one matrix cell, whose row and column are its odd and even subsets. Use the side with fewer labels per subset for columns. This bounds the column length by three labels per subset. Ties put odd labels on rows.

A block contributes one unit to every cell in a rectangle. Its rows are the eligible row subsets of the block and its columns are the eligible column subsets. The code generates the rows one at a time, carrying all blocks containing that row. It adds one to every eligible column for each of those blocks, including its block index in a second field. The low 16 bits of the unsigned accumulator count incidences exactly. The high 16 bits accumulate indices modulo 65,536. Only when the count equals one is that index used, in which case it identifies the unique covering block without ambiguity. Summing over parity splits counts every target exactly once.

The total number of cells must be binom(v,t), and their total multiplicity must be the block count times binom(k,t). Both equalities are checked. Any zero cell witnesses a coverage gap. A cell of multiplicity one is a private target for its sole block. For a complete design, removing that block uncovers exactly its private targets. If every block has a private target, the list is inclusion-minimal. This property permits smaller designs after changing blocks and gives no global lower bound.

## Output fields

The first output line gives block count, target count, gaps, incidence sum, count of singly covered targets, maximum target multiplicity, number of blocks without a private target, minimum and maximum private counts over blocks, and the first block's private count. The second line lists each block's private count in input order. The CSV adds parameters and a digest for the exact file.
