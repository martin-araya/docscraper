
# decodeNil(forKey:)

Decodes a null value for the given key.
```swift
func decodeNil(forKey key: Key) throws -> Bool
```

## Parameters

The key that the decoded value is associated with.
## Return Value

Whether the encountered value was null.
## Discussion

`DecodingError.keyNotFound` if `self` does not have an entry for the given key.