
# container(keyedBy:)

Returns the data stored in this decoder as represented in a container keyed by the given key type.
```swift
func container<Key>(keyedBy type: Key.Type) throws -> KeyedDecodingContainer<Key> where Key : CodingKey
```

## Parameters

The key type to use for the container.
## Return Value

A keyed decoding container view into this decoder.
## Discussion

`DecodingError.typeMismatch` if the encountered stored value is not a keyed container.