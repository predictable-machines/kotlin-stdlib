---
predictable: spec
---
## Specification Details
- **ID:** SPEC-006
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNodeIterators.kt

### Description
`TreeNodeIterators.kt` — Tree node iterators. Can fail: “`valueOf` can fail with the error "IllegalArgumentException: No enum constant com.javiersc.kotlin.stdlib.tree.TreeNodeIterators.".” 1 stated failure.

### Notation

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, stated-failure]` — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Requirements

#### TreeNodeIterators.valueOf <!-- predictable:group -->

##### REQ-0001 [implemented, stated-failure]
Calling `valueOf` can fail with the error "IllegalArgumentException: No enum constant com.javiersc.kotlin.stdlib.tree.TreeNodeIterators.".

<!-- predictable:inferred -->

<!-- predictable:subject=TreeNodeIterators.valueOf -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNodeIterators.kt:0](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNodeIterators.kt#L0)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-006/REQ-0001.md -->
