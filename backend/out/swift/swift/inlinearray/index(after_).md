
# index(after:)

Returns the position immediately after the given index.
```swift
borrowing func index(after i: Index) -> Index
```

## Parameters

A valid index of the array. `i` must be less than `endIndex`.
## Return Value

The index immediately after `i`.
## Discussion

O(1)