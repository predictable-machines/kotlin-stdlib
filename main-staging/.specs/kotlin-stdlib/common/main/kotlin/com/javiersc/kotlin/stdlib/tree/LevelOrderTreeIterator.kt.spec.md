---
predictable: spec
---
## Specification Details
- **ID:** SPEC-009
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/LevelOrderTreeIterator.kt

### Description
`LevelOrderTreeIterator.kt` — Level order tree iterator. `LevelOrderTreeIterator` carries `stack`. Checks: “`LevelOrderTreeIterator.next` only works when the `length` of the `stack` of the `LevelOrderTreeIterator` is greater than 0.” 1 requirement: 1 verified.

### Notation

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, verified]` — the operation checks this and refuses when it fails. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Analysis

#### LevelOrderTreeIterator.next <!-- predictable:group -->

##### ANL-0003 [implemented, verified]
`LevelOrderTreeIterator.next` only works when the `length` of the `stack` of the `LevelOrderTreeIterator` is greater than 0.

<!-- predictable:analysis -->

<!-- predictable:subject=LevelOrderTreeIterator.next -->

<!-- predictable:vc=il1.empty-sequence -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/LevelOrderTreeIterator.kt:31-35](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/LevelOrderTreeIterator.kt#L31-L35)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-009/ANL-0003.md -->
