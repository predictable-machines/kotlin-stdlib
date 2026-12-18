---
predictable: spec
---
## Specification Details
- **ID:** SPEC-005
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt

### Description
`Iterable.kt` — Iterable. This project's call graph records DIRECT calls only, so a function passed to a container, destructured into an exported binding, or reached through a dynamic lookup is not one it can see. Within that limit it records no call to this module. At least one of its operations is exported. Can fail: “`getIndex` can fail with the error "NoSuchElementException: Collection size is lower than".” 12 stated failures.

### Notation

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, stated-failure]` — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Requirements

#### IterableKt.getIndex <!-- predictable:group -->

##### REQ-0001 [implemented, stated-failure]
Calling `getIndex` can fail with the error "NoSuchElementException: Collection size is lower than".

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.getIndex -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:137-156](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L137-L156)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0001.md -->

#### IterableKt.penultimate <!-- predictable:group -->

##### REQ-0002 [implemented, stated-failure]
Calling `penultimate` can fail with the error "NoSuchElementException: Collection is empty.".

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.penultimate -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:91-114](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L91-L114)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0002.md -->

##### REQ-0003 [implemented, stated-failure]
Calling `penultimate` can fail with the error "NoSuchElementException: Collection size is lower than 2.".

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.penultimate -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:91-114](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L91-L114)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0003.md -->

#### IterableKt.eighth <!-- predictable:group -->

##### REQ-0004 [implemented, stated-failure]
Calling `eighth` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.eighth -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:64](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L64)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0004.md -->

#### IterableKt.fifth <!-- predictable:group -->

##### REQ-0005 [implemented, stated-failure]
Calling `fifth` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.fifth -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:37](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L37)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0005.md -->

#### IterableKt.forth <!-- predictable:group -->

##### REQ-0006 [implemented, stated-failure]
Calling `forth` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.forth -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:28](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L28)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0006.md -->

#### IterableKt.ninth <!-- predictable:group -->

##### REQ-0007 [implemented, stated-failure]
Calling `ninth` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.ninth -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:73](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L73)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0007.md -->

#### IterableKt.second <!-- predictable:group -->

##### REQ-0008 [implemented, stated-failure]
Calling `second` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.second -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:10](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L10)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0008.md -->

#### IterableKt.seventh <!-- predictable:group -->

##### REQ-0009 [implemented, stated-failure]
Calling `seventh` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.seventh -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:55](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L55)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0009.md -->

#### IterableKt.sixth <!-- predictable:group -->

##### REQ-0010 [implemented, stated-failure]
Calling `sixth` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.sixth -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:46](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L46)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0010.md -->

#### IterableKt.tenth <!-- predictable:group -->

##### REQ-0011 [implemented, stated-failure]
Calling `tenth` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.tenth -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:82](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L82)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0011.md -->

#### IterableKt.third <!-- predictable:group -->

##### REQ-0012 [implemented, stated-failure]
Calling `third` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition.

<!-- predictable:inferred -->

<!-- predictable:subject=IterableKt.third -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt:19](../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/Iterable.kt#L19)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-005/REQ-0012.md -->
