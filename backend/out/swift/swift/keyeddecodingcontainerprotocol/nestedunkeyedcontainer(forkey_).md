
# nestedUnkeyedContainer(forKey:)

Returns the data stored for the given key as represented in an unkeyed container.
```swift
func nestedUnkeyedContainer(forKey key: Key) throws -> any UnkeyedDecodingContainer
```

## Parameters

The key that the nested container is associated with.
## Return Value

An unkeyed decoding container view into `self`.
## Discussion

`DecodingError.typeMismatch` if the encountered stored value is not an unkeyed container.