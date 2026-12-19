# Answering Dingying Ma's distinct-powers question for generator classes of size at most seven

**Authors:** Haobo Ma, Wenlin Zhang

Using transversals of Latin arrays, we answer affirmatively Dingying Ma's open question on classes of size four (Remark 2.2, p. 3 and Section 9, p. 16 of arXiv:2611.13582v1). Let A be an n-element subset of a finite group with no elements of orders 2 through n+1. If at most seven members of A generate any one cyclic subgroup, we can order them so that a₁, a₂², …, aₙⁿ are distinct. In particular, this settles the seven-element case of Sun's conjecture for finite groups.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25425279](https://doi.org/10.5281/zenodo.25425279)
- Concept DOI: [https://doi.org/10.5281/zenodo.25425278](https://doi.org/10.5281/zenodo.25425278)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [ma-2026-distinct-powers-four](https://mathesis-omega-research.apps.chrono-ai.fun/papers/ma-2026-distinct-powers-four?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Answering Dingying Ma's distinct-powers question for generator classes of size at most seven. Mathesis, version 2. https://doi.org/10.5281/zenodo.25425279

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/63b025c1ec4b0af76a3f9fa50ef642af16f8d1bf/D5/S3/FiniteGroups/SubsetProducts/MaDistinctPowersFour.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/63b025c1ec4b0af76a3f9fa50ef642af16f8d1bf/D5/S3/FiniteGroups/SubsetProducts/MaDistinctPowersFour.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/63b025c1ec4b0af76a3f9fa50ef642af16f8d1bf/D5/S3/FiniteGroups/SubsetProducts/MaDistinctPowersFour.lean) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/63b025c1ec4b0af76a3f9fa50ef642af16f8d1bf/D5/S3/FiniteGroups/SubsetProducts/MaDistinctPowersFour.lean) | No public receipt |
| Lemma (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/63b025c1ec4b0af76a3f9fa50ef642af16f8d1bf/D5/S3/FiniteGroups/SubsetProducts/MaDistinctPowersFour.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
