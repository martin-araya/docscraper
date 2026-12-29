
# ExpressibleByUnicodeScalarLiteral

A type that can be initialized with a string literal containing a single Unicode scalar value.
```swift
protocol ExpressibleByUnicodeScalarLiteral
```

## Overview

The `String`, `StaticString`, `Character`, and `Unicode.Scalar` types all conform to the `ExpressibleByUnicodeScalarLiteral` protocol. You can initialize a variable of any of these types using a string literal that holds a single Unicode scalar.
```swift
let ñ: Unicode.Scalar = "ñ"
print(ñ)
// Prints "ñ"
```

## Conforming to ExpressibleByUnicodeScalarLiteral

To add `ExpressibleByUnicodeScalarLiteral` conformance to your custom type, implement the required initializer.
## Inherited By

[ExpressibleByExtendedGraphemeClusterLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyextendedgraphemeclusterliteral) · [ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation) · [ExpressibleByStringLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebystringliteral) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol)
## Conforming Types

[Character](https://docs.swift.org/latest/documentation/swift/character) · [StaticString](https://docs.swift.org/latest/documentation/swift/staticstring) · [String](https://docs.swift.org/latest/documentation/swift/string) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar)
## String Literals

- [ExpressibleByStringLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebystringliteral)
- [ExpressibleByExtendedGraphemeClusterLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyextendedgraphemeclusterliteral)
- [ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation)
- [StringInterpolationProtocol](https://docs.swift.org/latest/documentation/swift/stringinterpolationprotocol)
- [DefaultStringInterpolation](https://docs.swift.org/latest/documentation/swift/defaultstringinterpolation)