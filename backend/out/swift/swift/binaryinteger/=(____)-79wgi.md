
# %=(\_:\_:)

Divides the first value by the second and stores the remainder in the left-hand-side variable.
```swift
static func %= (lhs: inout Self, rhs: Self)
```

## Parameters

The value to divide.
The value to divide `lhs` by. `rhs` must not be zero.
## Discussion

The result has the same sign as `lhs` and has a magnitude less than `rhs.magnitude`.
```swift
var x = 22
x %= 5
// x == 2

var y = 22
y %= -5
// y == 2

var z = -22
z %= -5
// z == -2
```

## Arithmetic with Assignment

- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/+=(_:_:))
- [-=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/-=(_:_:))
- [\*=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/*=(_:_:))
- [/=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/_=(_:_:)-20xv1)