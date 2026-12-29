
# decode(\_:forKey:)

Decodes a value of the given type for the given key.
```swift
func decode(_ type: UInt128.Type, forKey key: Key) throws -> UInt128
```

## Parameters

The type of value to decode.
The key that the decoded value is associated with.
## Return Value

A value of the requested type, if present for the given key and convertible to the requested type.
## Discussion

`DecodingError.typeMismatch` if the encountered encoded value is not convertible to the requested type.
`DecodingError.keyNotFound` if `self` does not have an entry for the given key.
`DecodingError.valueNotFound` if `self` has a null entry for the given key.