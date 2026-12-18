---
predictable: spec
---
## Specification Details
- **ID:** SPEC-007
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/List.kt

### Description
`List.kt` — List. REFUTED: “`ListKt.removeDuplicateEmptyLines` only works when the value of `lastOrNull`(the value of `lines`(`acc`)) is not null.” 1 requirement: 1 violated.

### Notation

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, violated]` — the analysis found a case where the condition fails. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Analysis

#### ListKt.removeDuplicateEmptyLines <!-- predictable:group -->

##### ANL-0001 [implemented, violated]
`ListKt.removeDuplicateEmptyLines` only works when the value of `lastOrNull`(the value of `lines`(`acc`)) is not null.

<!-- predictable:analysis -->

<!-- predictable:subject=ListKt.removeDuplicateEmptyLines -->

<!-- predictable:vc=il1.null-dereference -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/List.kt:4-9](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/List.kt#L4-L9)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-007/ANL-0001.md -->
