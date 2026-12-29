
# advanced(by:)

Returns a value that is offset the specified distance from this value.
```swift
func advanced(by n: Int) -> Int
```

## Parameters

The distance to advance this value.
## Return Value

A value that is offset from this value by `n`.
## Discussion

Use the `advanced(by:)` method in generic code to offset a value by a specified distance. If you’re working directly with numeric values, use the addition operator (`+`) instead of this method.
For a value `x`, a distance `n`, and a value `` y = x.advanced(by: n) ``, `` x.distance(to: y) == n ``.
## Infrequently Used Functionality

- [init()](https://docs.swift.org/latest/documentation/swift/int/init())
- [init(integerLiteral:)](https://docs.swift.org/latest/documentation/swift/int/init(integerliteral:))
- [Int.IntegerLiteralType](https://docs.swift.org/latest/documentation/swift/int/integerliteraltype)
- [distance(to:)](https://docs.swift.org/latest/documentation/swift/int/distance(to:))