
# replaceSubrange(\_:with:)

Inherited from `RangeReplaceableCollection.replaceSubrange(_:with:)`.
```swift
mutating func replaceSubrange<C>(_ subRange: Range<Index>, with newElements: C) where C : Collection, Base.Element == C.Element
```