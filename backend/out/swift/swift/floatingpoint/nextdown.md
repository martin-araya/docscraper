
# nextDown

The greatest representable value that compares less than this value.
```swift
var nextDown: Self { get }
```

## Discussion

For any finite value `x`, `x.nextDown` is less than `x`. For `nan` or `-infinity`, `x.nextDown` is `x` itself. The following special cases also apply:
- If `x` is `infinity`, then `x.nextDown` is `greatestFiniteMagnitude`.
- If `x` is `leastNonzeroMagnitude`, then `x.nextDown` is `0.0`.
- If `x` is zero, then `x.nextDown` is `-leastNonzeroMagnitude`.
- If `x` is `-greatestFiniteMagnitude`, then `x.nextDown` is `-infinity`.

## Querying a floating point value

- [sign](https://docs.swift.org/latest/documentation/swift/floatingpoint/sign)
- [significand](https://docs.swift.org/latest/documentation/swift/floatingpoint/significand)
- [exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.property)
- [Exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.associatedtype)
- [floatingPointClass](https://docs.swift.org/latest/documentation/swift/floatingpoint/floatingpointclass)
- [FloatingPointClassification](https://docs.swift.org/latest/documentation/swift/floatingpointclassification)
- [ulp](https://docs.swift.org/latest/documentation/swift/floatingpoint/ulp)
- [nextUp](https://docs.swift.org/latest/documentation/swift/floatingpoint/nextup)