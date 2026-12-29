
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

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/init(_:)-57jx7)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/init(_:)-7ft14)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint/init(_:)-1nijh)