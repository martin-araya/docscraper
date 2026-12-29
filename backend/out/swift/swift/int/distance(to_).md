
# distance(to:)

Returns the distance from this value to the given value, expressed as a stride.
```swift
func distance(to other: Int) -> Int
```

## Parameters

The value to calculate the distance to.
## Return Value

The distance from this value to `other`.
## Discussion

For two values `x` and `y`, and a distance `` n = x.distance(to: y) ``, `` x.advanced(by: n) == y ``.
## Infrequently Used Functionality

- [init()](https://docs.swift.org/latest/documentation/swift/int/init())
- [init(integerLiteral:)](https://docs.swift.org/latest/documentation/swift/int/init(integerliteral:))
- [Int.IntegerLiteralType](https://docs.swift.org/latest/documentation/swift/int/integerliteraltype)
- [advanced(by:)](https://docs.swift.org/latest/documentation/swift/int/advanced(by:))