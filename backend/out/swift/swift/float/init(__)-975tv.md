
# init(\_:)

Creates a new instance initialized to the given value.
```swift
init(_ other: Float)
```

## Parameters

The value to use for the new instance.
## Discussion

The value of `other` is represented exactly by the new instance. A NaN passed as `other` results in another NaN, with a signaling NaN value converted to quiet NaN.
```swift
let x: Float = 21.25
let y = Float(x)
// y == 21.25

let z = Float(Float.nan)
// z.isNaN == true
```

## Converting Floating-Point Values

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1488f)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1oh9p)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1kp2p)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-11orc)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-ussz)
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/float/init(signof:magnitudeof:))
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/float/init(sign:exponent:significand:))