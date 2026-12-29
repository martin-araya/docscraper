
# properties

Properties of this scalar defined by the Unicode standard.
```swift
var properties: Properties { get }
```

## Discussion

Use this property to access the Unicode properties of a Unicode scalar value. The following code tests whether a string contains any math symbols:
```swift
let question = "Which is larger, 3 * 3 * 3 or 10 + 10 + 10?"
let hasMathSymbols = question.unicodeScalars.contains(where: {
    $0.properties.isMath
})
// hasMathSymbols == true
```

## Inspecting a Scalar

- [value](https://docs.swift.org/latest/documentation/swift/unicode/scalar/value)
- [Unicode.Scalar.Properties](https://docs.swift.org/latest/documentation/swift/unicode/scalar/properties-swift.struct)
- [hash(into:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/hash(into:))
- [isASCII](https://docs.swift.org/latest/documentation/swift/unicode/scalar/isascii)