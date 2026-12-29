
# difference(from:by:)

Returns the difference needed to produce this collection’s ordered elements from the given collection, using the given predicate as an equivalence test.
```swift
func difference<C>(from other: C, by areEquivalent: (C.Element, Element) -> Bool) -> CollectionDifference<Element> where C : BidirectionalCollection, Self.Element == C.Element
```

## Parameters

The base state.
A closure that returns a Boolean value indicating whether two elements are equivalent.
## Return Value

The difference needed to produce the receiver’s state from the parameter’s state.
## Discussion

This function does not infer element moves. If you need to infer moves, call the `inferringMoves()` method on the resulting difference.
Worst case performance is O(*n* \* *m*), where *n* is the count of this collection and *m* is `other.count`. You can expect faster execution when the collections share many common elements.
## Creating and Applying Differences

- [applying(\_:)](https://docs.swift.org/latest/documentation/swift/string/applying(_:))
- [difference(from:)](https://docs.swift.org/latest/documentation/swift/string/difference(from:))