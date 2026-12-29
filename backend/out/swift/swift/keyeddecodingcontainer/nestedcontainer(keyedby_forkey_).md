
# nestedContainer(keyedBy:forKey:)

Returns the data stored for the given key as represented in a container keyed by the given key type.
```swift
func nestedContainer<NestedKey>(keyedBy type: NestedKey.Type, forKey key: Key) throws -> KeyedDecodingContainer<NestedKey> where NestedKey : CodingKey
```

## Parameters

The key type to use for the container.
The key that the nested container is associated with.
## Return Value

A keyed decoding container view into `self`.
## Discussion

`DecodingError.typeMismatch` if the encountered stored value is not a keyed container.