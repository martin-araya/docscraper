
# replaceSubrange(\_:with:)

Inherited from `RangeReplaceableCollection.replaceSubrange(_:with:)`.
```swift
mutating func replaceSubrange<C>(_ subrange: Range<Index>, with newElements: C) where C : Collection, Self.Element == C.Element
```