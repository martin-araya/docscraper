
# init(exactly:)

Creates a new instance from the given value, if it can be represented exactly.
```swift
init?<Source>(exactly value: Source) where Source : BinaryFloatingPoint
```

## Parameters

A floating-point value to be converted.
## Discussion

If the given floating-point value cannot be represented exactly, the result is `nil`.
## Converting with No Loss of Precision

- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-89na7)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-89pn7)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-6l5fa)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-1h1oe)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-8ho5q)