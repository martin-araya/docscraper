
# superDecoder(forKey:)

Returns a `Decoder` instance for decoding `super` from the container associated with the given key.
```swift
func superDecoder(forKey key: Key) throws -> any Decoder
```

## Parameters

The key to decode `super` for.
## Return Value

A new `Decoder` to pass to `super.init(from:)`.
## Discussion

`DecodingError.keyNotFound` if `self` does not have an entry for the given key.
`DecodingError.valueNotFound` if `self` has a null entry for the given key.