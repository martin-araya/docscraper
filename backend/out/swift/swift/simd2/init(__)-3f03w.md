
# init(\_:)

Creates a vector from the given sequence.
```swift
init<S>(_ scalars: S) where S : Sequence, Self.Scalar == S.Element
```

## Parameters

The elements to use in the vector.
## Discussion

`scalars` must have the same number of elements as the vector type.