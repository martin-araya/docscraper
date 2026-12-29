
# init(\_:)

Creates a new instance that approximates the given value.
```swift
init(_ other: Float80)
```

## Parameters

The value to use for the new instance.
## Discussion

The value of `other` is rounded to a representable value, if necessary. A NaN passed as `other` results in another NaN, with a signaling NaN value converted to quiet NaN.
```swift
let x: Float80 = 21.25
let y = Double(x)
// y == 21.25

let z = Double(Float80.nan)
// z.isNaN == true
```

## Converting Floating-Point Values

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-1488d)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-o1k9)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-5h7qh)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-aeox)
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/double/init(sign:exponent:significand:))
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/double/init(signof:magnitudeof:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-1oh9r)