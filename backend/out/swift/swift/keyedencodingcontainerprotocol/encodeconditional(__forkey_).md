
# encodeConditional(\_:forKey:)

Encodes a reference to the given object only if it is encoded unconditionally elsewhere in the payload (previously, or in the future).
```swift
mutating func encodeConditional<T>(_ object: T, forKey key: Key) throws where T : AnyObject, T : Encodable
```

## Parameters

The object to encode.
The key to associate the object with.
## Discussion

For encoders which don’t support this feature, the default implementation encodes the given object unconditionally.
`EncodingError.invalidValue` if the given value is invalid in the current context for this format.