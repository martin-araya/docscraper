
# nestedContainer(keyedBy:)

Decodes a nested container keyed by the given type.
```swift
mutating func nestedContainer<NestedKey>(keyedBy type: NestedKey.Type) throws -> KeyedDecodingContainer<NestedKey> where NestedKey : CodingKey
```

## Parameters

The key type to use for the container.
## Return Value

A keyed decoding container view into `self`.
## Discussion

`DecodingError.typeMismatch` if the encountered stored value is not a keyed container.