
# decode(\_:)

Decodes a single value of the given type.
```swift
func decode(_ type: UInt64.Type) throws -> UInt64
```

## Parameters

The type to decode as.
## Return Value

A value of the requested type.
## Discussion

`DecodingError.typeMismatch` if the encountered encoded value cannot be converted to the requested type.
`DecodingError.valueNotFound` if the encountered encoded value is null.