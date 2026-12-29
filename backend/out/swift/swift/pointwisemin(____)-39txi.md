
# pointwiseMin(\_:\_:)

The lanewise minimum of two vectors.
```swift
func pointwiseMin<T>(_ a: T, _ b: T) -> T where T : SIMD, T.Scalar : FloatingPoint
```

## Discussion

Each element of the result is the minimum of the corresponding elements of the inputs.
## Supporting Functions

- [all(\_:)](https://docs.swift.org/latest/documentation/swift/all(_:))
- [any(\_:)](https://docs.swift.org/latest/documentation/swift/any(_:))
- [pointwiseMax(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemax(_:_:)-29hn2)
- [pointwiseMax(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemax(_:_:)-2k6er)
- [pointwiseMin(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemin(_:_:)-8v95p)