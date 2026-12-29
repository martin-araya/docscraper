
# init(exactly:)

Creates a new value, if the given integer can be represented exactly.
```swift
init?<Source>(exactly value: Source) where Source : BinaryInteger
```

## Parameters

The integer to convert to a floating-point value.
## Discussion

If the given integer cannot be represented exactly, the result is `nil`.
## Creating a floating point value

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(_:)-2f8bx)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(_:)-2xwlo)
- [init(sign:exponent:significand:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(sign:exponent:significand:))
- [init(signOf:magnitudeOf:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/init(signof:magnitudeof:))