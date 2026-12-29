
# ulp

The unit in the last place of this value.
```swift
var ulp: Self { get }
```

## Discussion

This is the unit of the least significant digit in this value’s significand. For most numbers `x`, this is the difference between `x` and the next greater (in magnitude) representable number. There are some edge cases to be aware of:
- If `x` is not a finite number, then `x.ulp` is NaN.
- If `x` is very small in magnitude, then `x.ulp` may be a subnormal number. If a type does not support subnormals, `x.ulp` may be rounded to zero.
- `greatestFiniteMagnitude.ulp` is a finite number, even though the next greater representable value is `infinity`.

See also the `ulpOfOne` static property.
## Querying a floating point value

- [sign](https://docs.swift.org/latest/documentation/swift/floatingpoint/sign)
- [significand](https://docs.swift.org/latest/documentation/swift/floatingpoint/significand)
- [exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.property)
- [Exponent](https://docs.swift.org/latest/documentation/swift/floatingpoint/exponent-swift.associatedtype)
- [floatingPointClass](https://docs.swift.org/latest/documentation/swift/floatingpoint/floatingpointclass)
- [FloatingPointClassification](https://docs.swift.org/latest/documentation/swift/floatingpointclassification)
- [nextDown](https://docs.swift.org/latest/documentation/swift/floatingpoint/nextdown)
- [nextUp](https://docs.swift.org/latest/documentation/swift/floatingpoint/nextup)