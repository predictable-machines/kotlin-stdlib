---
predictable: spec
---
## Specification Details
- **ID:** SPEC-021
- **Name:** kotlin-stdlib/common/main/kotlin/com/javiersc/kotlin/stdlib/graph/Graph.kt

### Description
`Graph.kt` — Graph. This project's call graph records DIRECT calls only, so a function passed to a container, destructured into an exported binding, or reached through a dynamic lookup is not one it can see. Within that limit it records no call to this module. At least one of its operations is exported. `Vertex` carries `index` and `value`; `Edge` carries `source` and `destination`; and 1 more shape. `Graph` declares `<get-renderer>`, `<get-circularVertexes>`, `<get-hasCircularVertexes>`, `<get-duplicatedVertexes>`, `<get-hasDuplicatedVertexes>`, `<get-missingVertexes>` and `<get-hasMissingVertexes>`. No requirements recorded yet — 41 declarations were examined and no obligation was decided about them.
