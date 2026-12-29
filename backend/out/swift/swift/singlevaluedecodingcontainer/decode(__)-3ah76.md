
# decode(\_:)

Decodes a single value of the given type.
```swift
func decode<T>(_ type: T.Type) throws -> T where T : Decodable
```

## Parameters

The type to decode as.
## Return Value

A value of the requested type.
## Discussion

`DecodingError.typeMismatch` if the encountered encoded value cannot be converted to the requested type.
`DecodingError.valueNotFound` if the encountered encoded value is null.