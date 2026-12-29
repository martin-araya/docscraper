
# any(\_:)

True if any lane of mask is true.
```swift
func any<Storage>(_ mask: SIMDMask<Storage>) -> Bool where Storage : SIMD, Storage.Scalar : FixedWidthInteger, Storage.Scalar : SignedInteger
```

## Supporting Functions

- [all(\_:)](https://docs.swift.org/latest/documentation/swift/all(_:))
- [pointwiseMax(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemax(_:_:)-29hn2)
- [pointwiseMax(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemax(_:_:)-2k6er)
- [pointwiseMin(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemin(_:_:)-39txi)
- [pointwiseMin(\_:\_:)](https://docs.swift.org/latest/documentation/swift/pointwisemin(_:_:)-8v95p)