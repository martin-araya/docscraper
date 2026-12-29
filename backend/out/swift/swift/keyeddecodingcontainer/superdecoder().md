
# superDecoder()

Returns a `Decoder` instance for decoding `super` from the container associated with the default `super` key.
```swift
func superDecoder() throws -> any Decoder
```

## Discussion

Equivalent to calling `superDecoder(forKey:)` with `` Key(stringValue: "super", intValue: 0) ``.
`DecodingError.keyNotFound` if `self` does not have an entry for the default `super` key.
`DecodingError.valueNotFound` if `self` has a null entry for the default `super` key.