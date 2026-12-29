
# encodeNil(forKey:)

Encodes a null value for the given key.
```swift
mutating func encodeNil(forKey key: Key) throws
```

## Parameters

The key to associate the value with.
## Discussion

`EncodingError.invalidValue` if a null value is invalid in the current context for this format.