
# superDecoder()

Decodes a nested container and returns a `Decoder` instance for decoding `super` from that container.
```swift
mutating func superDecoder() throws -> any Decoder
```

## Return Value

A new `Decoder` to pass to `super.init(from:)`.
## Discussion

`DecodingError.valueNotFound` if the encountered encoded value is null, or of there are no more values to decode.