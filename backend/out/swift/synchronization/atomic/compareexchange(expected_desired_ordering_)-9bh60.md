
# compareExchange(expected:desired:ordering:)

Perform an atomic compare and exchange operation on the current value, applying the specified memory ordering.
```swift
func compareExchange(expected: consuming Value, desired: consuming Value, ordering: AtomicUpdateOrdering) -> (exchanged: Bool, original: Value)
```

## Parameters

The expected current value.
The desired new value.
The memory ordering to apply on this operation.
## Return Value

A tuple `` (exchanged, original) ``, where `exchanged` is true if the exchange was successful, and `original` is the original value.
## Discussion

This operation performs the following algorithm as a single atomic transaction:
```swift
atomic(self) { currentValue in
  let original = currentValue
  guard original == expected else { return (false, original) }
  currentValue = desired
  return (true, original)
}
```

This method implements a “strong” compare and exchange operation that does not permit spurious failures.