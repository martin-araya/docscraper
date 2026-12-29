
# KeyedDecodingContainer

A concrete container that provides a view into a decoder’s storage, making the encoded properties of a decodable type accessible by keys.
```swift
struct KeyedDecodingContainer<K> where K : CodingKey
```

## Conforms To

[KeyedDecodingContainerProtocol](https://docs.swift.org/latest/documentation/swift/keyeddecodingcontainerprotocol)
## Decoding Containers

- [SingleValueDecodingContainer](https://docs.swift.org/latest/documentation/swift/singlevaluedecodingcontainer)
- [KeyedDecodingContainerProtocol](https://docs.swift.org/latest/documentation/swift/keyeddecodingcontainerprotocol)
- [UnkeyedDecodingContainer](https://docs.swift.org/latest/documentation/swift/unkeyeddecodingcontainer)