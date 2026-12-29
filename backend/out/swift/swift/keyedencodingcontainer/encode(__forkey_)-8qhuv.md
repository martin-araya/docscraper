
# encode(\_:forKey:)

Encodes the given value for the given key.
```swift
mutating func encode(_ value: UInt128, forKey key: Key) throws
```

## Parameters

The value to encode.
The key to associate the value with.
## Discussion

`EncodingError.invalidValue` if the given value is invalid in the current context for this format.