
# init(\_:)

Creates a new instance initialized to the given value.
```swift
init(_ other: Double)
```

## Parameters

The value to use for the new instance.
## Discussion

The value of `other` is represented exactly by the new instance. A NaN passed as `other` results in another NaN, with a signaling NaN value converted to quiet NaN.
```swift
let x: Double = 21.25
let y = Double(x)
// y == 21.25

let z = Double(Double.nan)
// z.isNaN == true
```

## Converting Floating-Point Values

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-1488d)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-5h7qh)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-aeox)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-9z7ob)
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/double/init(sign:exponent:significand:))
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/double/init(signof:magnitudeof:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-1oh9r)