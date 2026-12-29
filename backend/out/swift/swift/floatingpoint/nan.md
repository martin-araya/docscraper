
# nan

A quiet NaN (“not a number”).
```swift
static var nan: Self { get }
```

## Discussion

A NaN compares not equal, not greater than, and not less than every value, including itself. Passing a NaN to an operation generally results in NaN.
```swift
let x = 1.21
// x > Double.nan == false
// x < Double.nan == false
// x == Double.nan == false
```

Because a NaN always compares not equal to itself, to test whether a floating-point value is NaN, use its `isNaN` property instead of the equal-to operator (`==`). In the following example, `y` is NaN.
```swift
let y = x + Double.nan
print(y == Double.nan)
// Prints "false"
print(y.isNaN)
// Prints "true"
```

## Accessing numeric constants

- [infinity](https://docs.swift.org/latest/documentation/swift/floatingpoint/infinity)
- [pi](https://docs.swift.org/latest/documentation/swift/floatingpoint/pi)
- [radix](https://docs.swift.org/latest/documentation/swift/floatingpoint/radix)
- [signalingNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/signalingnan)
- [ulpOfOne](https://docs.swift.org/latest/documentation/swift/floatingpoint/ulpofone)