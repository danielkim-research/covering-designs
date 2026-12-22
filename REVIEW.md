# What was checked

Internal computational and literature review, 20 December 2026. The reviewers were OpenAI Codex agents working on the project. This is a record of the checks and their limits. External peer review is pending.

## Mathematical checks

- **All 29 lists.** We checked the format, hashes, sizes, label ranges, distinctness and full coverage of the explicit block lists. A separate [incidence count](multiplicity/) splits targets by label parity and counts each target's covering blocks. The sum of multiplicities in each case equals the number of blocks times the number of targets per block. No gaps were found. Removing the first block in each list exposed exactly the gaps predicted by that block's private targets.
- **Eight grouping minima.** We examined whole small sections after fixed deletions, treating the large sections separately. [Feasible groups and weight bounds](note/) coincide for these eight instances. A construction that splits a section or changes the deletion pattern need not respect those minima.
- **Splits and substitutions.** Disjoint omitted sets give a sufficient condition for a split. A missed target would have to intersect more disjoint sets than it has elements. The substitution argument covers the initial extended lists. Exhaustive checks establish the smaller counts of 407, 1,614 and 1,814 after copies are removed.
- **Colors and repairs.** A separate enumeration of dual lines found 1,716 all-large lines in the anchored case and 16,731 in the unanchored case. The three assignments left 39, 65 and 354 deficient intersections. Each was matched to a small section with enough room to cover it together with all new labels. The [replay program](sections/replay.py) reconstructs the certificates.
- **Dependencies.** The 329-block list for (78,22,4) and the 1,304-block list for (79,23,5) each add a common point to another list. The six-set result on 80 points combines 9,970 blocks on 79 points with 1,614 blocks extended by one point. Several other counts can be inferred by point deletion. We count each parameter triple once.

## Prior work and limits

[Calderbank and Kantor, Example FE3](https://doi.org/10.1112/blms/18.2.97) describe the same cyclic model of Hill’s cap. [Innamorati, Table 4](https://doi.org/10.3390/math14071137) records a partition into Baer subplanes. [Gordon, Kuperberg and Patashnik](https://arxiv.org/abs/math/9502238) discuss induced coverings, local replacement and combinations. See the [paper](paper/Covering-Bounds.pdf) for the field-reduction sources and [the supplement](sections/) for credits for the earlier base counts. We have not established equivalence to the lists underlying those counts.

Targeted searches of literature and public code did not locate the same complete trace projection, coloring and matching recipe for these parameters. Unindexed sources, other descriptions or concurrent submissions may exist. The six linked comparison tables in the [index](README.md) are mutable. Coverage, novelty and repository acceptance are separate questions. No unrestricted optimum is claimed.
