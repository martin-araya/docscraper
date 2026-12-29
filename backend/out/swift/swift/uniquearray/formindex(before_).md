
# formIndex(before:)

Replaces the given index with its predecessor.
```swift
func formIndex(before index: inout Int)
```

## Parameters

A valid index of the array. `i` must be greater than `startIndex`.
## Discussion

To improve performance, this method does not validate that the given index is valid before decrementing it. Index validation is deferred until the resulting index is used to access an element. This optimization may be removed in future versions; do not rely on it.
O(1)