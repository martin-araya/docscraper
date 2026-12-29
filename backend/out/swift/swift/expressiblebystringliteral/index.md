
# ExpressibleByStringLiteral

A type that can be initialized with a string literal.
```swift
protocol ExpressibleByStringLiteral : ExpressibleByExtendedGraphemeClusterLiteral
```

## Overview

The `String` and `StaticString` types conform to the `ExpressibleByStringLiteral` protocol. You can initialize a variable or constant of either of these types using a string literal of any length.
```swift
let picnicGuest = "Deserving porcupine"
```

## Conforming to ExpressibleByStringLiteral

To add `ExpressibleByStringLiteral` conformance to your custom type, implement the required initializer.
## Inherits From

[ExpressibleByExtendedGraphemeClusterLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyextendedgraphemeclusterliteral) · [ExpressibleByUnicodeScalarLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyunicodescalarliteral)
## Inherited By

[ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol)
## Conforming Types

[StaticString](https://docs.swift.org/latest/documentation/swift/staticstring) · [String](https://docs.swift.org/latest/documentation/swift/string) · [Substring](https://docs.swift.org/latest/documentation/swift/substring)
## String Literals

- [ExpressibleByExtendedGraphemeClusterLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyextendedgraphemeclusterliteral)
- [ExpressibleByUnicodeScalarLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyunicodescalarliteral)
- [ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation)
- [StringInterpolationProtocol](https://docs.swift.org/latest/documentation/swift/stringinterpolationprotocol)
- [DefaultStringInterpolation](https://docs.swift.org/latest/documentation/swift/defaultstringinterpolation)