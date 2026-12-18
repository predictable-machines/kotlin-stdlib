---
predictable: overview
---
## Project overview

`main-staging` is made of 2 areas — build logic and kotlin stdlib — described area by area below. This run looked at `build-logic/src/main/kotlin`, `kotlin-stdlib/android/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/android/unitTest/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/androidNativeArm32/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/androidNativeArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/androidNativeX64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/androidNativeX86/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/iosArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/iosSimulatorArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/iosX64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/js/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/jvm/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/linuxArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/linuxX64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/macosArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/macosX64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/mingwX64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/tvosArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/tvosSimulatorArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/tvosX64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/wasmJs/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/wasmWasi/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/watchosArm32/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/watchosArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/watchosDeviceArm64/main/kotlin/com/javiersc/kotlin/stdlib`, `kotlin-stdlib/watchosSimulatorArm64/main/kotlin/com/javiersc/kotlin/stdlib` and `kotlin-stdlib/watchosX64/main/kotlin/com/javiersc/kotlin/stdlib` only — `kotlin-test` (8 source files) are in this repository and were not examined, so nothing below describes them. Written by the run of 2026-12-18T10:59:55+00:00[UTC].

`main-staging` — 24 modules. 5 carry an inferred requirement, 8 requirements: 3 violated, 5 verified. 15 stated failures. Here `verified` means the operation performs that check in its own code, read from the code — nothing in this run was proved as a theorem.

Needs attention: 3 violated requirements, all in `kotlin-stdlib`. The analysis produced 18 obligations in all: 1 reachable from current code, 8 not known to be reached by any caller, 8 at entry points nothing in the project calls and 1 the operations state and check as requirements. The requirements and the observed behaviours are on the specification pages themselves, and Needs attention below lists one finding per class of defect, so a class with several findings gets one row and the rest are on the pages below.

`obligation` — one thing this run had to settle about one operation, most often that a particular failure cannot be reached. The 85 above are counted in these, and an obligation is not a finding: one the run could not settle reaches a page only when it can be stated as something a caller could act on.
`class of defect` — the family a row stands for, not one occurrence. A class can hold several distinct checks, so one row can stand for several findings. The module list further down gives each file's own counts.

### How these numbers reconcile

14 of the stated failures on those pages come from the deterministic inference rather than from this analysis, so they are counted in the module census at the top of this page and not in the obligation total above. The rest name a throw and the condition that reaches it, and no caller this analysis can see is known to meet that condition — so they are counted here rather than stated as something a caller must do. 1 of those 8 are on their own pages as failures the operation can raise, each naming the function that performs the check; the other 7 are among the findings in Predictable Code (the Control Center, or your editor).

5 of 24 modules produced an inferred requirement. The other 19 produced none — that is not evidence they are correct. Here, a module is a translated source file with at least one declaration; test files are not counted. This analysis looked at 383 functions: 9 carry an obligation it could not discharge, 367 came back clean, and 7 it began and did not finish. 4 of those 9 do not reach a page: an obligation this analysis cannot state in a way a reader could act on is counted here and withheld there. 364 of the 367 had no recorded obligation, so nothing was established about those. Here `clean` means this analysis refuted nothing, never that nothing is wrong. No requirement was proved in this run: `verified` means the operation performs the check in its own code, read from that code, and nothing here was discharged as a theorem.

### `build-logic`

Its modules are grouped in 1 part: `src` (2).

0 of 2 modules carry an inferred requirement.

### `kotlin-stdlib`

Its modules are grouped in 2 parts: `common` (20) and `jvm` (2).

Modules: Ansi colors · Boolean · Char sequence · Either and 18 more

5 of 22 modules carry an inferred requirement, 8 requirements: 3 violated, 5 verified. 15 stated failures. Not every row below repeats its requirement as a count, so the tallies there add up to fewer than this.

- `Files.kt` — `resource` can fail with the error "IllegalStateException: File not found".
- `Iterable.kt` — `getIndex` can fail with the error "NoSuchElementException: Collection size is lower than"; `penultimate` can fail with the error "NoSuchElementException: Collection is empty."; `penultimate` can fail with the error "NoSuchElementException: Collection size is lower than 2."; `eighth`, `fifth`, `forth`, `ninth`, `second`, `seventh`, `sixth`, `tenth` and `third` can be rejected with the error "NoSuchElementException: Collection size is lower than" — it delegates to `getIndex`, which enforces that precondition. 12 stated failures. `getIndex` has 4 failure conditions and 1 of them is stated on its page and `penultimate` has 5 failure conditions and 2 of them are stated on its page — the rest are in the findings in Predictable Code (the Control Center, or your editor).
- `LevelOrderTreeIterator.kt` — Requires for `next`: the `length` of the `stack` of the `LevelOrderTreeIterator` is greater than 0 [verified].
- `List.kt` — Requires for `removeDuplicateEmptyLines`: the value of `lastOrNull`(the value of `lines`(`acc`)) is not null [violated].
- `PostOrderTreeIterator.kt` — Requires for `next`: the `length` of the `stack` of the `PostOrderTreeIterator` is greater than 0 [verified].
- `Strings.kt` — Requires for `endWithNewLine`: the value of `lastOrNull`(the value of `lines`(the `StringsKt`)) is not null [violated].
- `TreeNode.kt` — Requires for `child`: `childDeclaration` is not null [verified]; for `path`: the `parent` of `node` is not null [violated]; for `removeChild`: the `_parent` of `child` is not null [verified] and 1 more rule. `path` can fail with the error `TreeNodeException`. 4 requirements: 1 violated, 3 verified. 1 stated failure.
- `TreeNodeIterators.kt` — `valueOf` can fail with the error "IllegalArgumentException: No enum constant com.javiersc.kotlin.stdlib.tree.TreeNodeIterators.".

A requirement is a condition an operation needs in order not to fail in the way its own row names — an operation with several failures carries a row for each, and meeting one says nothing about the others. Some a caller supplies, others the operation establishes and checks itself. Nobody has checked the callers.

**verified** — the operation checks this and refuses when it fails.
**violated** — the analysis found a case where the condition fails.

**stated failure** — the operation is stated to fail with a named error — a behaviour it has, and one this analysis did not settle as prevented.
