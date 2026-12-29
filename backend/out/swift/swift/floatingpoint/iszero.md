
# isZero

A Boolean value indicating whether the instance is equal to zero.
```swift
var isZero: Bool { get }
```

## Discussion

The `isZero` property of a value `x` is `true` when `x` represents either `-0.0` or `+0.0`. `x.isZero` is equivalent to the following comparison: `` x == 0.0 ``.
```swift
let x = -0.0
x.isZero        // true
x == 0.0        // true
```

## Querying a floating point value’s state

- [isCanonical](https://docs.swift.org/latest/documentation/swift/floatingpoint/iscanonical)
- [isFinite](https://docs.swift.org/latest/documentation/swift/floatingpoint/isfinite)
- [isInfinite](https://docs.swift.org/latest/documentation/swift/floatingpoint/isinfinite)
- [isNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/isnan)
- [isNormal](https://docs.swift.org/latest/documentation/swift/floatingpoint/isnormal)
- [isSignalingNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/issignalingnan)
- [isSubnormal](https://docs.swift.org/latest/documentation/swift/floatingpoint/issubnormal)