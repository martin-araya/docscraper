
# pointwiseMax(\_:\_:)

The lanewise maximum of two vectors.
```swift
func pointwiseMax<T>(_ a: T, _ b: T) -> T where T : SIMD, T.Scalar : Comparable
```

## Discussion

Each element of the result is the minimum of the corresponding elements of the inputs.
## Supporting Functions

- [all(\_:)](https://docs.swift.org/latest/documentation/swift/all(_:))
- [any(\_:)](https://docs.swift.org/latest/documentation/swift/any(_:))
- [pointwiseMax(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemax(_:_:)-29hn2)
- [pointwiseMin(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemin(_:_:)-39txi)
- [pointwiseMin(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemin(_:_:)-8v95p)