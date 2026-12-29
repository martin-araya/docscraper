
# init(unicodeScalarLiteral:)

Creates a Unicode scalar with the specified value.
```swift
init(unicodeScalarLiteral value: Unicode.Scalar)
```

## Discussion

Do not call this initializer directly. It may be used by the compiler when you use a string literal to initialize a `Unicode.Scalar` instance.
```swift
let letterK: Unicode.Scalar = "K"
print(letterK)
// Prints "K"
```

In this example, the assignment to the `letterK` constant is handled by this initializer behind the scenes.
## Creating a Scalar

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-2oo2e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-5d6us)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-9eo1y)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-18u1m)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-96l5f)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-4p868)