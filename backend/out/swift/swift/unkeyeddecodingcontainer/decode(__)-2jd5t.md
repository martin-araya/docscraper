
# decode(\_:)

Decodes a value of the given type.
```swift
mutating func decode<T>(_ type: T.Type) throws -> T where T : Decodable
```

## Parameters

The type of value to decode.
## Return Value

A value of the requested type, if present for the given key and convertible to the requested type.
## Discussion

`DecodingError.typeMismatch` if the encountered encoded value is not convertible to the requested type.
`DecodingError.valueNotFound` if the encountered encoded value is null, or of there are no more values to decode.