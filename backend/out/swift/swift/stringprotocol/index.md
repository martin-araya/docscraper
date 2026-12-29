
# StringProtocol

A type that can represent a string as a collection of characters.
```swift
protocol StringProtocol : BidirectionalCollection, Comparable, ExpressibleByStringInterpolation, Hashable, LosslessStringConvertible, TextOutputStream, TextOutputStreamable where Self.Element == Character, Self.Index == String.Index, Self.StringInterpolation == DefaultStringInterpolation, Self.SubSequence : StringProtocol
```

## Overview

Do not declare new conformances to `StringProtocol`. Only the `String` and `Substring` types in the standard library are valid conforming types.
## Inherits From

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [ExpressibleByExtendedGraphemeClusterLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyextendedgraphemeclusterliteral) · [ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation) · [ExpressibleByStringLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebystringliteral) · [ExpressibleByUnicodeScalarLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyunicodescalarliteral) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [LosslessStringConvertible](https://docs.swift.org/latest/documentation/swift/losslessstringconvertible) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence) · [TextOutputStream](https://docs.swift.org/latest/documentation/swift/textoutputstream) · [TextOutputStreamable](https://docs.swift.org/latest/documentation/swift/textoutputstreamable)
## Conforming Types

[String](https://docs.swift.org/latest/documentation/swift/string) · [Substring](https://docs.swift.org/latest/documentation/swift/substring)
## Related String Types

- [Substring](https://docs.swift.org/latest/documentation/swift/substring)
- [String.Index](https://docs.swift.org/latest/documentation/swift/string/index)
- [String.CharacterView](https://docs.swift.org/latest/documentation/swift/string/characterview)
- [String.UnicodeScalarView](https://docs.swift.org/latest/documentation/swift/string/unicodescalarview)
- [String.UTF16View](https://docs.swift.org/latest/documentation/swift/string/utf16view)
- [String.UTF8View](https://docs.swift.org/latest/documentation/swift/string/utf8view)
- [String.Iterator](https://docs.swift.org/latest/documentation/swift/string/iterator)
- [String.Output](https://docs.swift.org/latest/documentation/swift/string/output)