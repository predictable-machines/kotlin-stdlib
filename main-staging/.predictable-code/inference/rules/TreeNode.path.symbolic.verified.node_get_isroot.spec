rule "treeNode_path_ensures_node_get_isroot"
  tier: pure
  effect: pure
  given:
  when: call precondition "!(!(node.<get-isRoot>()))"
  then:
  contracts:
    pre: call ensures "!(!(node.<get-isRoot>()))"
  examples: