
# init(\_:)

Creates a Unicode scalar with the specified numeric value.
```swift
init?(_ v: UInt32)
```

## Parameters

The Unicode code point to use for the scalar. The initializer succeeds if `v` is a valid Unicode scalar value—that is, if `v` is in the range `0...0xD7FF` or `0xE000...0x10FFFF`. If `v` is an invalid Unicode scalar value, the result is `nil`.
## Discussion

For example, the following code sample creates a `Unicode.Scalar` instance with a value of an emoji character:
```swift
let codepoint: UInt32 = 127881
let emoji = Unicode.Scalar(codepoint)
print(emoji!)
// Prints "🎉"
```

In case of an invalid input value, nil is returned.
```swift
let codepoint: UInt32 = extValue   // This might be an invalid value
if let emoji = Unicode.Scalar(codepoint) {
  print(emoji)
} else {
  // Do something else
}
```

## Creating a Scalar

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-2oo2e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-5d6us)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-18u1m)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-96l5f)
- [init(unicodeScalarLiteral:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(unicodescalarliteral:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/init(_:)-4p868)