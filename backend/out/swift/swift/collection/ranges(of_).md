
# ranges(of:)

Finds and returns the ranges of the all occurrences of a given sequence within the collection.
```swift
func ranges<C>(of other: C) -> [Range<Index>] where C : Collection, Self.Element == C.Element
```

## Parameters

The sequence to search for.
## Return Value

A collection of ranges of all occurrences of `other`. Returns an empty collection if `other` is not found.