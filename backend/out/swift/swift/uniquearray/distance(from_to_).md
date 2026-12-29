
# distance(from:to:)

Returns the distance between two indices.
```swift
func distance(from start: Index, to end: Index) -> Int
```

## Parameters

A valid index of the collection.
Another valid index of the collection. If end is equal to start, the result is zero.
## Return Value

The distance between `start` and `end`.
## Discussion

To improve performance, this method does not validate that the given index is valid before offseting it. Index validation is deferred until the resulting index is used to access an element. This optimization may be removed in future versions; do not rely on it.
O(1)