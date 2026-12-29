
# CodingKeyRepresentable

A type that can be converted to and from a coding key.
```swift
protocol CodingKeyRepresentable
```

## Overview

With a `CodingKeyRepresentable` type, you can losslessly convert between a custom type and a `CodingKey` type.
Conforming a type to `CodingKeyRepresentable` lets you opt in to encoding and decoding `Dictionary` values keyed by the conforming type to and from a keyed container, rather than encoding and decoding the dictionary as an unkeyed container of alternating key-value pairs.
## Conforming Types

[Int](https://docs.swift.org/latest/documentation/swift/int) · [String](https://docs.swift.org/latest/documentation/swift/string)
## Custom Encoding and Decoding

- [Codable](https://docs.swift.org/latest/documentation/swift/codable)
- [Encodable](https://docs.swift.org/latest/documentation/swift/encodable)
- [Decodable](https://docs.swift.org/latest/documentation/swift/decodable)
- [CodingKey](https://docs.swift.org/latest/documentation/swift/codingkey)
- [CodingUserInfoKey](https://docs.swift.org/latest/documentation/swift/codinguserinfokey)