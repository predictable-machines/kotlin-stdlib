---
predictable: spec
---
## Specification Details
- **ID:** SPEC-008
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Strings.kt

### Description
`Strings.kt` — Strings. Called from `StringsTransformKt.TransformString` and `StringsTransformKt.transformString`, and possibly from places the call graph cannot see. REFUTED: “`StringsKt.endWithNewLine` only works when the value of `lastOrNull`(the value of `lines`(the `StringsKt`)) is not null.” 1 requirement: 1 violated.

### Notation

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, violated]` — the analysis found a case where the condition fails. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Analysis

#### StringsKt.endWithNewLine <!-- predictable:group -->

##### ANL-0002 [implemented, violated]
`StringsKt.endWithNewLine` only works when the value of `lastOrNull`(the value of `lines`(the `StringsKt`)) is not null.

<!-- predictable:analysis -->

<!-- predictable:subject=StringsKt.endWithNewLine -->

<!-- predictable:vc=il1.null-dereference -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Strings.kt:61-62](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Strings.kt#L61-L62)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-008/ANL-0002.md -->
