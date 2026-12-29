
# \<(\_:\_:)

Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.
```swift
static func < (lhs: borrowing Self, rhs: borrowing Self) -> Bool
```

## Parameters

A value to compare.
Another value to compare.
## Discussion

This function is the only requirement of the `Comparable` protocol. The remainder of the relational operator functions are implemented by the standard library for any type that conforms to `Comparable`.
## Comparable Requirements

- [\<=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/comparable/_=(_:_:)-buc5)
- [\>(\_:\_:)](https://docs.swift.org/latest/documentation/swift/comparable/_(_:_:)-8j02g)
- [\>=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/comparable/_=(_:_:)-4hu01)