
# firstRange(of:)

Finds and returns the range of the first occurrence of a given collection within this collection.
```swift
func firstRange<C>(of other: C) -> Range<Index>? where C : Collection, Self.Element == C.Element
```

## Parameters

The collection to search for.
## Return Value

A range in the collection of the first occurrence of `sequence`. Returns `nil` if `sequence` is not found.