
# difference(from:)

Returns the difference needed to produce this collection’s ordered elements from the given collection.
```swift
func difference<C>(from other: C) -> CollectionDifference<Element> where C : BidirectionalCollection, Self.Element == C.Element
```

## Parameters

The base state.
## Return Value

The difference needed to produce this collection’s ordered elements from the given collection.
## Discussion

This function does not infer element moves. If you need to infer moves, call the `inferringMoves()` method on the resulting difference.
Worst case performance is O(*n* \* *m*), where *n* is the count of this collection and *m* is `other.count`. You can expect faster execution when the collections share many common elements, or if `Element` conforms to `Hashable`.
## Creating and Applying Differences

- [applying(\_:)](https://docs.swift.org/latest/documentation/swift/string/applying(_:))
- [difference(from:by:)](https://docs.swift.org/latest/documentation/swift/string/difference(from:by:))