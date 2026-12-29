
# encode(\_:)

Encodes a single value of the given type.
```swift
mutating func encode<T>(_ value: T) throws where T : Encodable
```

## Parameters

The value to encode.
## Discussion

`EncodingError.invalidValue` if the given value is invalid in the current context for this format.
May not be called after a previous `self.encode(_:)` call.