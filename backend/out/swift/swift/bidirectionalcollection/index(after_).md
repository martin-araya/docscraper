
# index(after:)

Returns the position immediately after the given index.
```swift
override func index(after i: Index) -> Index
```

## Parameters

A valid index of the collection. `i` must be less than `endIndex`.
## Return Value

The index value immediately after `i`.
## Discussion

The successor of an index must be well defined. For an index `i` into a collection `c`, calling `` c.index(after: i) `` returns the same index every time.