
# abs(\_:)

Returns the absolute value of the given number.
```swift
func abs<T>(_ x: T) -> T where T : Comparable, T : SignedNumeric
```

## Parameters

A signed number.
## Return Value

The absolute value of `x`.
## Discussion

The absolute value of `x` must be representable in the same type. In particular, the absolute value of a signed, fixed-width integer type’s minimum cannot be represented.
```swift
let x = Int8.min
// x == -128
let y = abs(x)
// Overflow error
```

## Finding the Sign and Magnitude

- [magnitude](https://docs.swift.org/latest/documentation/swift/int/magnitude-swift.property)
- [Int.Magnitude](https://docs.swift.org/latest/documentation/swift/int/magnitude-swift.typealias)
- [signum()](https://docs.swift.org/latest/documentation/swift/int/signum())