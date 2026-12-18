---
predictable: spec
---
## Specification Details
- **ID:** SPEC-011
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt

### Description
`TreeNode.kt` — Tree node. This project's call graph records DIRECT calls only, so a function passed to a container, destructured into an exported binding, or reached through a dynamic lookup is not one it can see. Within that limit it records no call to this module. At least one of its operations is exported. `TreeNode` carries `value`, `_parent`, `_children` and `defaultIterator`. `ChildDeclarationInterface` declares `child`. REFUTED: “`TreeNode.path` only works when the `parent` of `node` is not null.” 4 requirements: 1 violated, 3 verified. 1 stated failure.

### Notation

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

`implemented` — the operation exists in the code; every machine-written row carries it.

Tags: `[implemented, verified]` — the operation checks this and refuses when it fails.
`[implemented, violated]` — the analysis found a case where the condition fails.
`[implemented, stated-failure]` — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented. Ids in the machine-managed sections below are assigned per run and are not stable references; cite the requirement's sentence.

### Analysis

#### TreeNode.child <!-- predictable:group -->

##### ANL-0005 [implemented, verified]
`TreeNode.child` only works when `childDeclaration` is not null.

<!-- predictable:analysis -->

<!-- predictable:subject=TreeNode.child -->

<!-- predictable:vc=il1.null-dereference -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt:48-54](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt#L48-L54)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-011/ANL-0005.md -->

#### TreeNode.path <!-- predictable:group -->

##### ANL-0006 [implemented, violated]
`TreeNode.path` only works when the `parent` of `node` is not null.

<!-- predictable:analysis -->

<!-- predictable:subject=TreeNode.path -->

<!-- predictable:vc=il1.null-dereference -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt:117-130](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt#L117-L130)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-011/ANL-0006.md -->

##### ANL-0007 [implemented, stated-failure]
Calling `path` can fail with the error `TreeNodeException`.

<!-- predictable:analysis -->

<!-- predictable:subject=TreeNode.path -->

<!-- predictable:vc=il2.domain-guard -->

<!-- predictable:throws=TreeNodeException -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt:117-130](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt#L117-L130)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-011/ANL-0007.md -->

#### TreeNode.removeChild <!-- predictable:group -->

##### ANL-0008 [implemented, verified]
`TreeNode.removeChild` only works when the `_parent` of `child` is not null.

<!-- predictable:analysis -->

<!-- predictable:subject=TreeNode.removeChild -->

<!-- predictable:vc=il1.null-dereference -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt:62-66](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt#L62-L66)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-011/ANL-0008.md -->

#### TreeNode.<get-depth> <!-- predictable:group -->

##### ANL-0009 [implemented, verified]
`tempParent` must not be null where this function reads through it.

<!-- predictable:analysis -->

<!-- predictable:subject=TreeNode.<get-depth> -->

<!-- predictable:vc=il1.null-dereference -->

- **Code locations:** [kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt:97-106](../../../../../../../../../../kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/tree/TreeNode.kt#L97-L106)

<!-- predictable:code-locations=.predictable-code/specs/locations/SPEC-011/ANL-0009.md -->
