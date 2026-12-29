
# KeyedEncodingContainer

A concrete container that provides a view into an encoder’s storage, making the encoded properties of an encodable type accessible by keys.
```swift
struct KeyedEncodingContainer<K> where K : CodingKey
```

## Conforms To

[KeyedEncodingContainerProtocol](https://docs.swift.org/latest/documentation/swift/keyedencodingcontainerprotocol)
## Encoding Containers

- [SingleValueEncodingContainer](https://docs.swift.org/latest/documentation/swift/singlevalueencodingcontainer)
- [KeyedEncodingContainerProtocol](https://docs.swift.org/latest/documentation/swift/keyedencodingcontainerprotocol)
- [UnkeyedEncodingContainer](https://docs.swift.org/latest/documentation/swift/unkeyedencodingcontainer)