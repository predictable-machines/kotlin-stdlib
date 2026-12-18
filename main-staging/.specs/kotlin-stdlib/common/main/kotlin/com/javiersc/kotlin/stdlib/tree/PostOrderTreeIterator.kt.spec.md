---
predictable: spec
---
## Specification Details
- **ID:** SPEC-010
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/PostOrderTreeIterator.kt

### Description
`PostOrderTreeIterator.kt` — Post order tree iterator. `PostOrderTreeIterator` carries `stack`. Checks: “`PostOrderTreeIterator.next` only works when the `length` of the `stack` of the `PostOrderTreeIterator` is greater than 0.” 1 requirement: 1 verified.

### Notation

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, verified]` — the operation checks this and refuses when it fails. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Analysis

#### PostOrderTreeIterator.next <!-- predictable:group -->

##### ANL-0004 [implemented, verified]
`PostOrderTreeIterator.next` only works when the `length` of the `stack` of the `PostOrderTreeIterator` is greater than 0.

<!-- predictable:analysis -->

<!-- predictable:subject=PostOrderTreeIterator.next -->

<!-- predictable:vc=il1.empty-sequence -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/PostOrderTreeIterator.kt:31-33](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/PostOrderTreeIterator.kt#L31-L33)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-010/ANL-0004.md -->
