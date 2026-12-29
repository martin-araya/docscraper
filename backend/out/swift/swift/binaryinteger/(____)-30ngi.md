
# %(\_:\_:)

Returns the remainder of dividing the first value by the second.
```swift
static func % (lhs: Self, rhs: Self) -> Self
```

## Parameters

The value to divide.
The value to divide `lhs` by. `rhs` must not be zero.
## Discussion

The result of the remainder operator (`%`) has the same sign as `lhs` and has a magnitude less than `rhs.magnitude`.
```swift
let x = 22 % 5
// x == 2
let y = 22 % -5
// y == 2
let z = -22 % -5
// z == -2
```

For any two integers `a` and `b`, their quotient `q`, and their remainder `r`, `` a == b * q + r ``.
## Arithmetic

- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/+(_:_:))
- [-(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/-(_:_:))
- [\*(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/*(_:_:))
- [/(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_(_:_:)-8zc6l)