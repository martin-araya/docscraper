
# wrappedSum()

Returns the sum of the scalars in the vector, computed with wrapping addition.
```swift
func wrappedSum() -> Self.Scalar
```

## Discussion

Equivalent to `` indices.reduce(into: 0) { $0 &+= self[$1] } ``.