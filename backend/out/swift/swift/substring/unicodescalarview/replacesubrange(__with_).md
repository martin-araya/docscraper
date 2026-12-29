
# replaceSubrange(\_:with:)

Inherited from `RangeReplaceableCollection.replaceSubrange(_:with:)`.
```swift
mutating func replaceSubrange<C>(_ subrange: Range<Index>, with replacement: C) where C : Collection, C.Element == Unicode.Scalar
```