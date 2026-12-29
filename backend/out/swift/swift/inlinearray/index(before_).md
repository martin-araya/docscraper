
# index(before:)

Returns the position immediately before the given index.
```swift
borrowing func index(before i: Index) -> Index
```

## Parameters

A valid index of the array. `i` must be greater than `startIndex`.
## Return Value

The index value immediately before `i`.
## Discussion

O(1)