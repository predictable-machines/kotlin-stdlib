rule "iterableKt_penultimate_guard_nosuchelementexception_collection_size_is_lower_than_2"
  tier: pure
  effect: pure
  given:
  when: true
  then:
    throw "NoSuchElementException: Collection size is lower than 2."
  examples:
    example "guard trips":
      inputs:
      expected: error "NoSuchElementException: Collection size is lower than 2."