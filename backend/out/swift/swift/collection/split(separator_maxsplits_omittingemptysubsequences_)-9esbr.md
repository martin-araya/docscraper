
# split(separator:maxSplits:omittingEmptySubsequences:)

Returns the longest possible subsequences of the collection, in order, around elements equal to the given separator.
```swift
func split<C>(separator: C, maxSplits: Int = .max, omittingEmptySubsequences: Bool = true) -> [SubSequence] where C : Collection, Self.Element == C.Element
```

## Parameters

The element to be split upon.
## Return Value

A collection of subsequences, split from this collection’s elements.
## Splitting and Joining Elements

- [split(separator:maxSplits:omittingEmptySubsequences:)](https://docs.swift.org/latest/documentation/swift/collection/split(separator:maxsplits:omittingemptysubsequences:)-6c22)
- [split(maxSplits:omittingEmptySubsequences:whereSeparator:)](https://docs.swift.org/latest/documentation/swift/collection/split(maxsplits:omittingemptysubsequences:whereseparator:))