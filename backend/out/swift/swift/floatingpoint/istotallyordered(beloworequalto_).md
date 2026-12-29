
# isTotallyOrdered(belowOrEqualTo:)

Returns a Boolean value indicating whether this instance should precede or tie positions with the given value in an ascending sort.
```swift
func isTotallyOrdered(belowOrEqualTo other: Self) -> Bool
```

## Parameters

A floating-point value to compare to this value.
## Return Value

`true` if this value is ordered below or the same as `other` in a total ordering of the floating-point type; otherwise, `false`.
## Discussion

This relation is a refinement of the less-than-or-equal-to operator (`<=`) that provides a total order on all values of the type, including signed zeros and NaNs.
The following example uses `isTotallyOrdered(belowOrEqualTo:)` to sort an array of floating-point values, including some that are NaN:
```swift
var numbers = [2.5, 21.25, 3.0, .nan, -9.5]
numbers.sort { !$1.isTotallyOrdered(belowOrEqualTo: $0) }
print(numbers)
// Prints "[-9.5, 2.5, 3.0, 21.25, nan]"
```

The `isTotallyOrdered(belowOrEqualTo:)` method implements the total order relation as defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Comparing values

- [isEqual(to:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isequal(to:))
- [isLess(than:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/isless(than:))
- [isLessThanOrEqualTo(\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/islessthanorequalto(_:))
- [maximum(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/maximum(_:_:))
- [maximumMagnitude(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/maximummagnitude(_:_:))
- [minimum(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/minimum(_:_:))
- [minimumMagnitude(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/minimummagnitude(_:_:))