
# radix

The radix, or base of exponentiation, for a floating-point type.
```swift
static var radix: Int { get }
```

## Discussion

The magnitude of a floating-point value `x` of type `F` can be calculated by using the following formula, where `**` is exponentiation:
```swift
x.significand * (F.radix ** x.exponent)
```

A conforming type may use any integer radix, but values other than 2 (for binary floating-point types) or 10 (for decimal floating-point types) are extraordinarily rare in practice.
## Accessing numeric constants

- [infinity](https://docs.swift.org/latest/documentation/swift/floatingpoint/infinity)
- [nan](https://docs.swift.org/latest/documentation/swift/floatingpoint/nan)
- [pi](https://docs.swift.org/latest/documentation/swift/floatingpoint/pi)
- [signalingNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/signalingnan)
- [ulpOfOne](https://docs.swift.org/latest/documentation/swift/floatingpoint/ulpofone)