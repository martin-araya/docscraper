
# BooleanLiteralType

The default type for an otherwise-unconstrained Boolean literal.
```swift
typealias BooleanLiteralType = Bool
```

## Discussion

When you create a constant or variable using one of the Boolean literals `true` or `false`, the resulting type is determined by the `BooleanLiteralType` alias. For example:
```swift
let isBool = true
print("isBool is a '\(type(of: isBool))'")
// Prints "isBool is a 'Bool'"
```

The type aliased by `BooleanLiteralType` must conform to the `ExpressibleByBooleanLiteral` protocol.
## Basic Values

- [IntegerLiteralType](https://docs.swift.org/latest/documentation/swift/integerliteraltype)
- [FloatLiteralType](https://docs.swift.org/latest/documentation/swift/floatliteraltype)