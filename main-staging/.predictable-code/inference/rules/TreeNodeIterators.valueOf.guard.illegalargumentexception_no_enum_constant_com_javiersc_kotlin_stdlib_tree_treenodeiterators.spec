rule "treeNodeIterators_valueOf_guard_illegalargumentexception_no_enum_constant_com_javiersc_kotlin_stdlib_tree_treenodeiterators"
  tier: pure
  effect: pure
  given:
  when: true
  then:
    throw "IllegalArgumentException: No enum constant com.javiersc.kotlin.stdlib.tree.TreeNodeIterators."
  examples:
    example "guard trips":
      inputs:
      expected: error "IllegalArgumentException: No enum constant com.javiersc.kotlin.stdlib.tree.TreeNodeIterators."