
# init(exactly:)

Creates a new instance initialized to the given value, if it can be represented without rounding.
```swift
init?(exactly other: Double)
```

## Parameters

The value to use for the new instance.
## Discussion

If `other` can’t be represented as an instance of `Float` without rounding, the result of this initializer is `nil`. In particular, passing NaN as `other` always results in `nil`.
```swift
let x: Double = 21.25
let y = Float(exactly: x)
// y == Optional.some(21.25)

let z = Float(exactly: Double.nan)
// z == nil
```

## Converting with No Loss of Precision

- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-8esr8)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-89pn7)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-6l5fa)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-1h1oe)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/float/init(exactly:)-8ho5q)