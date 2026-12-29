
# maximum(\_:\_:)

Returns the greater of the two given values.
```swift
static func maximum(_ x: Self, _ y: Self) -> Self
```

## Parameters

A floating-point value.
Another floating-point value.
## Return Value

The greater of `x` and `y`, or whichever is a number if the other is NaN.
## Discussion

This method returns the maximum of two values, preserving order and eliminating NaN when possible. For two values `x` and `y`, the result of `` maximum(x, y) `` is `x` if `` x > y ``, `y` if `` x <= y ``, or whichever of `x` or `y` is a number if the other is a quiet NaN. If both `x` and `y` are NaN, or either `x` or `y` is a signaling NaN, the result is NaN.
```swift
Double.maximum(10.0, -25.0)
// 10.0
Double.maximum(10.0, .nan)
// 10.0
Double.maximum(.nan, -25.0)
// -25.0
Double.maximum(.nan, .nan)
// nan
```

The `maximum` method implements the `maxNum` operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Comparing values

- [isEqual(to:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isequal(to:))
- [isLess(than:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isless(than:))
- [isLessThanOrEqualTo(\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/islessthanorequalto(_:))
- [isTotallyOrdered(belowOrEqualTo:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/istotallyordered(beloworequalto:))
- [maximumMagnitude(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/maximummagnitude(_:_:))
- [minimum(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/minimum(_:_:))
- [minimumMagnitude(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/minimummagnitude(_:_:))