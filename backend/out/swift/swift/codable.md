
# Codable

A type that can convert itself into and out of an external representation.
```swift
typealias Codable = Encodable & Decodable
```

## Discussion

`Codable` is a type alias for the `Encodable` and `Decodable` protocols. When you use `Codable` as a type or a generic constraint, it matches any type that conforms to both protocols.
## Custom Encoding and Decoding

- [Encodable](https://docs.swift.org/latest/documentation/swift/encodable)
- [Decodable](https://docs.swift.org/latest/documentation/swift/decodable)
- [CodingKey](https://docs.swift.org/latest/documentation/swift/codingkey)
- [CodingKeyRepresentable](https://docs.swift.org/latest/documentation/swift/codingkeyrepresentable)
- [CodingUserInfoKey](https://docs.swift.org/latest/documentation/swift/codinguserinfokey)