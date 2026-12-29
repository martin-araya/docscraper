
# isFinite

A Boolean value indicating whether this instance is finite.
```swift
var isFinite: Bool { get }
```

## Discussion

All values other than NaN and infinity are considered finite, whether normal or subnormal.  For NaN, both `isFinite` and `isInfinite` are false.
## Querying a floating point value’s state

- [isCanonical](https://docs.swift.org/latest/documentation/swift/floatingpoint/iscanonical)
- [isInfinite](https://docs.swift.org/latest/documentation/swift/floatingpoint/isinfinite)
- [isNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/isnan)
- [isNormal](https://docs.swift.org/latest/documentation/swift/floatingpoint/isnormal)
- [isSignalingNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/issignalingnan)
- [isSubnormal](https://docs.swift.org/latest/documentation/swift/floatingpoint/issubnormal)
- [isZero](https://docs.swift.org/latest/documentation/swift/floatingpoint/iszero)