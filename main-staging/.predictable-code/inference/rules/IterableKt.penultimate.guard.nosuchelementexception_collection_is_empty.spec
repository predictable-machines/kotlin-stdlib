rule "iterableKt_penultimate_guard_nosuchelementexception_collection_is_empty"
  tier: pure
  effect: pure
  given:
  when: true
  then:
    throw "NoSuchElementException: Collection is empty."
  examples:
    example "guard trips":
      inputs:
      expected: error "NoSuchElementException: Collection is empty."