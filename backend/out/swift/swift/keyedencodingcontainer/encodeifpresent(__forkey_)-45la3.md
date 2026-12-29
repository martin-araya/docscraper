
# encodeIfPresent(\_:forKey:)

Encodes the given value for the given key if it is not `nil`.
```swift
mutating func encodeIfPresent<T>(_ value: T?, forKey key: Key) throws where T : Encodable
```

## Parameters

The value to encode.
The key to associate the value with.
## Discussion

`EncodingError.invalidValue` if the given value is invalid in the current context for this format.