
# quotientAndRemainder(dividingBy:)

Returns the quotient and remainder of this value divided by the given value.
```swift
func quotientAndRemainder(dividingBy rhs: Self) -> (quotient: Self, remainder: Self)
```

## Parameters

The value to divide this value by.
## Return Value

A tuple containing the quotient and remainder of this value divided by `rhs`. The remainder has the same sign as `lhs`.
## Discussion

Use this method to calculate the quotient and remainder of a division at the same time.
```swift
let x = 1_000_000
let (q, r) = x.quotientAndRemainder(dividingBy: 933)
// q == 1071
// r == 757
```

## Performing Calculations

- [Binary Integer Operators](https://docs.swift.org/latest/documentation/swift/binary-integer-operators)
- [isMultiple(of:)](https://docs.swift.org/latest/documentation/swift/binaryinteger/ismultiple(of:))