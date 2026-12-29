
# ExpressibleByExtendedGraphemeClusterLiteral

A type that can be initialized with a string literal containing a single extended grapheme cluster.
```swift
protocol ExpressibleByExtendedGraphemeClusterLiteral : ExpressibleByUnicodeScalarLiteral
```

## Overview

An *extended grapheme cluster* is a group of one or more Unicode scalar values that approximates a single user-perceived character.  Many individual characters, such as “é”, “김”, and “🇮🇳”, can be made up of multiple Unicode scalar values. These code points are combined by Unicode’s boundary algorithms into extended grapheme clusters.
The `String`, `StaticString`, and `Character` types conform to the `ExpressibleByExtendedGraphemeClusterLiteral` protocol. You can initialize a variable or constant of any of these types using a string literal that holds a single character.
```swift
let snowflake: Character = "❄︎"
print(snowflake)
// Prints "❄︎"
```

## Conforming to ExpressibleByExtendedGraphemeClusterLiteral

To add `ExpressibleByExtendedGraphemeClusterLiteral` conformance to your custom type, implement the required initializer.
## Inherits From

[ExpressibleByUnicodeScalarLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyunicodescalarliteral)
## Inherited By

[ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation) · [ExpressibleByStringLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebystringliteral) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol)
## Conforming Types

[Character](https://docs.swift.org/latest/documentation/swift/character) · [StaticString](https://docs.swift.org/latest/documentation/swift/staticstring) · [String](https://docs.swift.org/latest/documentation/swift/string) · [Substring](https://docs.swift.org/latest/documentation/swift/substring)
## String Literals

- [ExpressibleByStringLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebystringliteral)
- [ExpressibleByUnicodeScalarLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyunicodescalarliteral)
- [ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation)
- [StringInterpolationProtocol](https://docs.swift.org/latest/documentation/swift/stringinterpolationprotocol)
- [DefaultStringInterpolation](https://docs.swift.org/latest/documentation/swift/defaultstringinterpolation)