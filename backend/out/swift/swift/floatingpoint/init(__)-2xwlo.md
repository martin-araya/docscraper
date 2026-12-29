
# init(\_:)

Creates a new value, rounded to the closest possible representation.
```swift
init(_ value: Int)
```

## Parameters

The integer to convert to a floating-point value.
## Discussion

If two representable values are equally close, the result is the value with more trailing zeros in its significand bit pattern.
## Creating a floating point value

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(_:)-2f8bx)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(exactly:))
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(sign:exponent:significand:))
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(signof:magnitudeof:))