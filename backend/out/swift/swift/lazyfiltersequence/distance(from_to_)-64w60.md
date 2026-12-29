
# distance(from:to:)

Returns the distance between two indices.
```swift
func distance(from start: Index, to end: Index) -> Int
```

## Parameters

A valid index of the collection.
Another valid index of the collection. If `end` is equal to `start`, the result is zero.
## Return Value

The distance between `start` and `end`. The result can be negative only if the collection conforms to the `BidirectionalCollection` protocol.
## Discussion

Unless the collection conforms to the `BidirectionalCollection` protocol, `start` must be less than or equal to `end`.
O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*k*), where *k* is the resulting distance.