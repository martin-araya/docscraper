
# isSubnormal

A Boolean value indicating whether the instance is subnormal.
```swift
var isSubnormal: Bool { get }
```

## Discussion

A *subnormal* value is a nonzero number that has a lesser magnitude than the smallest normal number. Subnormal values don’t use the full precision available to values of a type.
Zero is neither a normal nor a subnormal number. Subnormal numbers are often called *denormal* or *denormalized*—these are different names for the same concept.
## Querying a floating point value’s state

- [isCanonical](https://docs.swift.org/latest/documentation/swift/floatingpoint/iscanonical)
- [isFinite](https://docs.swift.org/latest/documentation/swift/floatingpoint/isfinite)
- [isInfinite](https://docs.swift.org/latest/documentation/swift/floatingpoint/isinfinite)
- [isNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/isnan)
- [isNormal](https://docs.swift.org/latest/documentation/swift/floatingpoint/isnormal)
- [isSignalingNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/issignalingnan)
- [isZero](https://docs.swift.org/latest/documentation/swift/floatingpoint/iszero)