
# nestedContainer(keyedBy:forKey:)

Stores a keyed encoding container for the given key and returns it.
```swift
mutating func nestedContainer<NestedKey>(keyedBy keyType: NestedKey.Type, forKey key: Key) -> KeyedEncodingContainer<NestedKey> where NestedKey : CodingKey
```

## Parameters

The key type to use for the container.
The key to encode the container for.
## Return Value

A new keyed encoding container.