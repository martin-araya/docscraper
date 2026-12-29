
# subscript(\_:)

Inherited from `MutableCollection.subscript(_:)`.
```swift
subscript<R>(r: R) -> SubSequence where R : RangeExpression, Self.Index == R.Bound { get set }
```