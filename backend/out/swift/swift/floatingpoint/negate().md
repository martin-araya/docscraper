
# negate()

Replaces this value with its additive inverse.
```swift
override mutating func negate()
```

## Discussion

The result is always exact. This example uses the `negate()` method to negate the value of the variable `x`:
```swift
var x = 21.5
x.negate()
// x == -21.5
```

## Performing calculations

- [addProduct(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/addproduct(_:_:))
- [addingProduct(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/addingproduct(_:_:))
- [remainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/remainder(dividingby:))
- [formRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/formremainder(dividingby:))
- [squareRoot()](https://docs.swift.org/latest/documentation/swift/floatingpoint/squareroot())
- [formSquareRoot()](https://docs.swift.org/latest/documentation/swift/floatingpoint/formsquareroot())
- [truncatingRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/truncatingremainder(dividingby:))
- [formTruncatingRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/formtruncatingremainder(dividingby:))