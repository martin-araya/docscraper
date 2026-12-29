
# nestedUnkeyedContainer()

Decodes an unkeyed nested container.
```swift
mutating func nestedUnkeyedContainer() throws -> any UnkeyedDecodingContainer
```

## Return Value

An unkeyed decoding container view into `self`.
## Discussion

`DecodingError.typeMismatch` if the encountered stored value is not an unkeyed container.