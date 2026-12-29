
# squareRoot()

Returns the square root of the value, rounded to a representable value.
```swift
func squareRoot() -> Self
```

## Return Value

The square root of the value.
## Discussion

The following example declares a function that calculates the length of the hypotenuse of a right triangle given its two perpendicular sides.
```swift
func hypotenuse(_ a: Double, _ b: Double) -> Double {
    return (a * a + b * b).squareRoot()
}

let (dx, dy) = (3.0, 4.0)
let distance = hypotenuse(dx, dy)
// distance == 5.0
```

## Performing calculations

- [addProduct(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/addproduct(_:_:))
- [addingProduct(\_:\_:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/addingproduct(_:_:))
- [remainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/remainder(dividingby:))
- [formRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/formremainder(dividingby:))
- [formSquareRoot()](https://docs.swift.org/latest/documentation/swift/floatingpoint/formsquareroot())
- [truncatingRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/truncatingremainder(dividingby:))
- [formTruncatingRemainder(dividingBy:)](https://docs.swift.org/latest/documentation/swift/floatingpoint/formtruncatingremainder(dividingby:))
- [negate()](https://docs.swift.org/latest/documentation/swift/floatingpoint/negate())