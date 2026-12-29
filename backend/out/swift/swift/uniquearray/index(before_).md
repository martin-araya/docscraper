
# index(before:)

Returns the position immediately before the given index.
```swift
func index(before index: Int) -> Int
```

## Parameters

A valid index of the array. `i` must be greater than `startIndex`.
## Return Value

The index immediately preceding `i`.
## Discussion

To improve performance, this method does not validate that the index is valid before decrementing it. Index validation is deferred until the resulting index is used to access an element. This optimization may be removed in future versions; do not rely on it.
O(1)