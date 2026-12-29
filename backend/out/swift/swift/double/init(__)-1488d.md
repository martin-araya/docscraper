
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

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-o1k9)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-5h7qh)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-aeox)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-9z7ob)
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/double/init(sign:exponent:significand:))
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/double/init(signof:magnitudeof:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/double/init(_:)-1oh9r)