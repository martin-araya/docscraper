
# minimumMagnitude(\_:\_:)

Returns the value with lesser magnitude.
```swift
static func minimumMagnitude(_ x: Self, _ y: Self) -> Self
```

## Parameters

A floating-point value.
Another floating-point value.
## Return Value

Whichever of `x` or `y` has lesser magnitude, or whichever is a number if the other is NaN.
## Discussion

This method returns the value with lesser magnitude of the two given values, preserving order and eliminating NaN when possible. For two values `x` and `y`, the result of `` minimumMagnitude(x, y) `` is `x` if `` x.magnitude <= y.magnitude ``, `y` if `` y.magnitude < x.magnitude ``, or whichever of `x` or `y` is a number if the other is a quiet NaN. If both `x` and `y` are NaN, or either `x` or `y` is a signaling NaN, the result is NaN.
```swift
Double.minimumMagnitude(10.0, -25.0)
// 10.0
Double.minimumMagnitude(10.0, .nan)
// 10.0
Double.minimumMagnitude(.nan, -25.0)
// -25.0
Double.minimumMagnitude(.nan, .nan)
// nan
```

The `minimumMagnitude` method implements the `minNumMag` operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Comparing values

- [isEqual(to:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isequal(to:))
- [isLess(than:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isless(than:))
- [isLessThanOrEqualTo(\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/islessthanorequalto(_:))
- [isTotallyOrdered(belowOrEqualTo:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/istotallyordered(beloworequalto:))
- [maximum(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/maximum(_:_:))
- [maximumMagnitude(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/maximummagnitude(_:_:))
- [minimum(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/minimum(_:_:))