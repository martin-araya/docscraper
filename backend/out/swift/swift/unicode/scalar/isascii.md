
# isASCII

A Boolean value indicating whether the Unicode scalar is an ASCII character.
```swift
var isASCII: Bool { get }
```

## Discussion

ASCII characters have a scalar value between 0 and 127, inclusive. For example:
```swift
let canyon = "Cañón"
for scalar in canyon.unicodeScalars {
    print(scalar, scalar.isASCII, scalar.value)
}
// Prints "C true 67"
// Prints "a true 97"
// Prints "ñ false 241"
// Prints "ó false 243"
// Prints "n true 110"
```

## Inspecting a Scalar

- [value](https://docs.swift.org/latest/documentation/swift/unicode/scalar/value)
- [properties](https://docs.swift.org/latest/documentation/swift/unicode/scalar/properties-swift.property)
- [Unicode.Scalar.Properties](https://docs.swift.org/latest/documentation/swift/unicode/scalar/properties-swift.struct)
- [hash(into:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/hash(into:))