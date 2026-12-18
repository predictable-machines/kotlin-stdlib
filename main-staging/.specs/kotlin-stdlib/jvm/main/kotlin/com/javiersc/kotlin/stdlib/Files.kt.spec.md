---
predictable: spec
---
## Specification Details
- **ID:** SPEC-004
- **Name:** kotlin-stdlib/jvm/main/kotlin/com/javiersc/kotlin/stdlib/Files.kt

### Description
`Files.kt` — Files. This project's call graph records DIRECT calls only, so a function passed to a container, destructured into an exported binding, or reached through a dynamic lookup is not one it can see. Within that limit it records no call to this module. At least one of its operations is exported. Can fail: “`resource` can fail with the error "IllegalStateException: File not found".” 1 stated failure.

### Notation

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, stated-failure]` — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Requirements

#### FilesKt.resource <!-- predictable:group -->

##### REQ-0001 [implemented, stated-failure]
Calling `resource` can fail with the error "IllegalStateException: File not found".

<!-- predictable:inferred -->

<!-- predictable:subject=FilesKt.resource -->

- **Code locations:** [kotlin-stdlib/jvm/main/kotlin/com/javiersc/kotlin/stdlib/Files.kt:36](../../../../../../../../../kotlin-stdlib/jvm/main/kotlin/com/javiersc/kotlin/stdlib/Files.kt#L36)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-004/REQ-0001.md -->
