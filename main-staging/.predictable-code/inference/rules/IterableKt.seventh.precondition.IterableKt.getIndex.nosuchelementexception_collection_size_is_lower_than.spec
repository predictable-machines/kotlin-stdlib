rule "iterableKt_seventh_inherits_IterableKt_getIndex_nosuchelementexception_collection_size_is_lower_than"
  tier: pure
  effect: pure
  given:
  when: call getIndex_would_throw "NoSuchElementException: Collection size is lower than"
  then:
    throw "NoSuchElementException: Collection size is lower than"
  examples:
    example "caller hits IterableKt.getIndex guard":
      inputs:
      expected: error "NoSuchElementException: Collection size is lower than"