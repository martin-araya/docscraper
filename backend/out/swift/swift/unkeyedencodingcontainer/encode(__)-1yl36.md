
# encode(\_:)

Encodes the given value.
```swift
mutating func encode(_ value: Double) throws
```

## Parameters

The value to encode.
## Discussion

`EncodingError.invalidValue` if the given value is invalid in the current context for this format.