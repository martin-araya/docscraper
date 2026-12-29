
# nextUp

The least representable value that compares greater than this value.
```swift
var nextUp: Self { get }
```

## Discussion

For any finite value `x`, `x.nextUp` is greater than `x`. For `nan` or `infinity`, `x.nextUp` is `x` itself. The following special cases also apply:
- If `x` is `-infinity`, then `x.nextUp` is `-greatestFiniteMagnitude`.
- If `x` is `-leastNonzeroMagnitude`, then `x.nextUp` is `-0.0`.
- If `x` is zero, then `x.nextUp` is `leastNonzeroMagnitude`.
- If `x` is `greatestFiniteMagnitude`, then `x.nextUp` is `infinity`.

## Querying a floating point value

- [sign](https://docs.swift.org/latest/documentation/swift/floatingpoint/sign)
- [significand](https://docs.swift.org/latest/documentation/swift/floatingpoint/significand)
- [exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.property)
- [Exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.associatedtype)
- [floatingPointClass](https://docs.swift.org/latest/documentation/swift/floatingpoint/floatingpointclass)
- [FloatingPointClassification](https://docs.swift.org/latest/documentation/swift/floatingpointclassification)
- [ulp](https://docs.swift.org/latest/documentation/swift/floatingpoint/ulp)
- [nextDown](https://docs.swift.org/latest/documentation/swift/floatingpoint/nextdown)