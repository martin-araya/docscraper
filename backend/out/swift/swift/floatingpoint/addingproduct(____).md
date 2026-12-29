
# addingProduct(\_:\_:)

Returns the result of adding the product of the two given values to this value, computed without intermediate rounding.
```swift
func addingProduct(_ lhs: Self, _ rhs: Self) -> Self
```

## Parameters

One of the values to multiply before adding to this value.
The other value to multiply.
## Return Value

The product of `lhs` and `rhs`, added to this value.
## Discussion

This method is equivalent to the C `fma` function and implements the `fusedMultiplyAdd` operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).
## Performing calculations

- [addProduct(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/addproduct(_:_:))
- [remainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/remainder(dividingby:))
- [formRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/formremainder(dividingby:))
- [squareRoot()](https://docs.swift.org/latest/documentation/swift/floatingpoint/squareroot())
- [formSquareRoot()](https://docs.swift.org/latest/documentation/swift/floatingpoint/formsquareroot())
- [truncatingRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/truncatingremainder(dividingby:))
- [formTruncatingRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/formtruncatingremainder(dividingby:))
- [negate()](https://docs.swift.org/latest/documentation/swift/floatingpoint/negate())