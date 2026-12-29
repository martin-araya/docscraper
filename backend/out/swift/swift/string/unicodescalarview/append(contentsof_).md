
# append(contentsOf:)

Appends the Unicode scalar values in the given sequence to the view.
```swift
mutating func append<S>(contentsOf newElements: S) where S : Sequence, S.Element == Unicode.Scalar
```

## Parameters

A sequence of Unicode scalar values.
## Discussion

O(*n*), where *n* is the length of the resulting view.