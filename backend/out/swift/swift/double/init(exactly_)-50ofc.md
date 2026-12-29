
# init(exactly:)

Creates a new instance initialized to the given value, if it can be represented without rounding.
```swift
init?(exactly other: Float16)
```

## Parameters

The value to use for the new instance.
## Discussion

If `other` can’t be represented as an instance of `Double` without rounding, the result of this initializer is `nil`. In particular, passing NaN as `other` always results in `nil`.
```swift
let x: Float16 = 21.25
let y = Double(exactly: x)
// y == Optional.some(21.25)

let z = Double(exactly: Float16.nan)
// z == nil
```

## Converting with No Loss of Precision

- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/double/init(exactly:)-8esra)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/double/init(exactly:)-1h1oc)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/double/init(exactly:)-2uexo)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/double/init(exactly:)-2l6p1)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/double/init(exactly:)-7cl0t)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/double/init(exactly:)-63925)