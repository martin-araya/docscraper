
# encodeNil()

Encodes a null value.
```swift
mutating func encodeNil() throws
```

## Discussion

`EncodingError.invalidValue` if a null value is invalid in the current context for this format.
May not be called after a previous `self.encode(_:)` call.