
# init(\_:)

Creates a new instance from the given value, rounded to the closest possible representation.
```swift
init<Source>(_ value: Source) where Source : BinaryFloatingPoint
```

## Parameters

A floating-point value to be converted.
## Discussion

If two representable values are equally close, the result is the value with more trailing zeros in its significand bit pattern.
## Converting Floating-Point Values

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1oh9p)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-1kp2p)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-975tv)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-11orc)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/float/init(_:)-ussz)
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/float/init(signof:magnitudeof:))
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/float/init(sign:exponent:significand:))