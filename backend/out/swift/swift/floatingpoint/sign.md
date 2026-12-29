
# sign

The sign of the floating-point value.
```swift
var sign: FloatingPointSign { get }
```

## Discussion

The `sign` property is `.minus` if the value’s signbit is set, and `.plus` otherwise. For example:
```swift
let x = -33.375
// x.sign == .minus
```

Don’t use this property to check whether a floating point value is negative. For a value `x`, the comparison `` x.sign == .minus `` is not necessarily the same as `` x < 0 ``. In particular, `` x.sign == .minus `` if `x` is -0, and while `` x < 0 `` is always `false` if `x` is NaN, `x.sign` could be either `.plus` or `.minus`.
## Querying a floating point value

- [significand](https://docs.swift.org/latest/documentation/swift/floatingpoint/significand)
- [exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.property)
- [Exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.associatedtype)
- [floatingPointClass](https://docs.swift.org/latest/documentation/swift/floatingpoint/floatingpointclass)
- [FloatingPointClassification](https://docs.swift.org/latest/documentation/swift/floatingpointclassification)
- [ulp](https://docs.swift.org/latest/documentation/swift/floatingpoint/ulp)
- [nextDown](https://docs.swift.org/latest/documentation/swift/floatingpoint/nextdown)
- [nextUp](https://docs.swift.org/latest/documentation/swift/floatingpoint/nextup)