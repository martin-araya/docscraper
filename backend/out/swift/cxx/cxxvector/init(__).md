
# init(\_:)

Creates a C++ vector containing the elements of a Swift Sequence.
```swift
init<S>(_ sequence: S) where S : Sequence, Self.Element == S.Element
```

## Discussion

This initializes the vector by copying every element of the sequence.
O(*n*), where *n* is the number of elements in the Swift sequence