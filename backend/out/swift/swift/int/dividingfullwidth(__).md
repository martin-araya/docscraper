
# dividingFullWidth(\_:)

Returns a tuple containing the quotient and remainder of dividing the given value by this value.
```swift
func dividingFullWidth(_ dividend: (high: Int, low: Int.Magnitude)) -> (quotient: Int, remainder: Int)
```

## Parameters

A tuple containing the high and low parts of a double-width integer. The `high` component of the value carries the sign, if the type is signed.
## Return Value

A tuple containing the quotient and remainder of `dividend` divided by this value.
## Discussion

The resulting quotient must be representable within the bounds of the type. If the quotient of dividing `dividend` by this value is too large to represent in the type, a runtime error will occur.
## Performing Double-Width Calculations

- [multipliedFullWidth(by:)](https://docs.swift.org/latest/documentation/swift/int/multipliedfullwidth(by:))