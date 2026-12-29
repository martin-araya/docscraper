
# init(\_:)

Creates a new instance that approximates the given value.
```swift
init(_ other: Float16)
```

## Parameters

The value to use for the new instance.
## Discussion

The value of `other` is rounded to a representable value, if necessary. A NaN passed as `other` results in another NaN, with a signaling NaN value converted to quiet NaN.
```swift
let x: Float16 = 21.25
let y = Float(x)
// y == 21.25

let z = Float(Float16.nan)
// z.isNaN == true
```

## Converting Floating-Point Values

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1488f)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1oh9p)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1kp2p)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-975tv)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-11orc)
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/float/init(signof:magnitudeof:))
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/float/init(sign:exponent:significand:))