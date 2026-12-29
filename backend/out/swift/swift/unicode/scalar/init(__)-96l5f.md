
# init(\_:)

Creates a Unicode scalar with the specified numeric value.
```swift
init?(_ v: Int)
```

## Parameters

The Unicode code point to use for the scalar. `v` must be a valid Unicode scalar value, in the ranges `0...0xD7FF` or `0xE000...0x10FFFF`. In case of an invalid unicode scalar value, nil is returned.
## Discussion

For example, the following code sample creates a `Unicode.Scalar` instance with a value of an emoji character:
```swift
let codepoint = 127881
let emoji = Unicode.Scalar(codepoint)!
print(emoji)
// Prints "🎉"
```

In case of an invalid input value, nil is returned.
```swift
let codepoint: UInt32 = extValue // This might be an invalid value.
if let emoji = Unicode.Scalar(codepoint) {
  print(emoji)
} else {
  // Do something else
}
```

## Creating a Scalar

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-2oo2e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-5d6us)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-9eo1y)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-18u1m)
- [init(unicodeScalarLiteral:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(unicodescalarliteral:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-4p868)