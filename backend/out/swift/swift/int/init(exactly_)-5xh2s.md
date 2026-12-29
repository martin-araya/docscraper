
# init(exactly:)

Creates an integer from the given floating-point value, if it can be represented exactly.
```swift
init?(exactly source: Float16)
```

## Parameters

A floating-point value to convert to an integer.
## Discussion

If the value passed as `source` is not representable exactly, the result is `nil`. In the following example, the constant `x` is successfully created from a value of `21.0`, while the attempt to initialize the constant `y` from `21.5` fails:
```swift
let x = Int(exactly: 21.0)
// x == Optional(21)
let y = Int(exactly: 21.5)
// y == nil
```

## Converting with No Loss of Precision

- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/int/init(exactly:)-7yhn6)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/int/init(exactly:)-77kq8)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/int/init(exactly:)-7qdwf)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/int/init(exactly:)-5kot1)