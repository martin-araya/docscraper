
# minimum(\_:\_:)

Returns the lesser of the two given values.
```swift
static func minimum(_ x: Self, _ y: Self) -> Self
```

## Parameters

A floating-point value.
Another floating-point value.
## Return Value

The minimum of `x` and `y`, or whichever is a number if the other is NaN.
## Discussion

This method returns the minimum of two values, preserving order and eliminating NaN when possible. For two values `x` and `y`, the result of `` minimum(x, y) `` is `x` if `` x <= y ``, `y` if `` y < x ``, or whichever of `x` or `y` is a number if the other is a quiet NaN. If both `x` and `y` are NaN, or either `x` or `y` is a signaling NaN, the result is NaN.
```swift
Double.minimum(10.0, -25.0)
// -25.0
Double.minimum(10.0, .nan)
// 10.0
Double.minimum(.nan, -25.0)
// -25.0
Double.minimum(.nan, .nan)
// nan
```

The `minimum` method implements the `minNum` operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Comparing values

- [isEqual(to:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isequal(to:))
- [isLess(than:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isless(than:))
- [isLessThanOrEqualTo(\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/islessthanorequalto(_:))
- [isTotallyOrdered(belowOrEqualTo:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/istotallyordered(beloworequalto:))
- [maximum(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/maximum(_:_:))
- [maximumMagnitude(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/maximummagnitude(_:_:))
- [minimumMagnitude(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/minimummagnitude(_:_:))