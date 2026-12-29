
# unkeyedContainer()

Returns the data stored in this decoder as represented in a container appropriate for holding values with no keys.
```swift
func unkeyedContainer() throws -> any UnkeyedDecodingContainer
```

## Return Value

An unkeyed container view into this decoder.
## Discussion

`DecodingError.typeMismatch` if the encountered stored value is not an unkeyed container.