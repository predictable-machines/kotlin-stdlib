rule "iterableKt_getIndex_guard_nosuchelementexception_collection_size_is_lower_than"
  tier: pure
  effect: pure
  given:
  when: true
  then:
    throw "NoSuchElementException: Collection size is lower than"
  examples:
    example "guard trips":
      inputs:
      expected: error "NoSuchElementException: Collection size is lower than"