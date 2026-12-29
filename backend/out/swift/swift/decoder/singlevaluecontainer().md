
# singleValueContainer()

Returns the data stored in this decoder as represented in a container appropriate for holding a single primitive value.
```swift
func singleValueContainer() throws -> any SingleValueDecodingContainer
```

## Return Value

A single value container view into this decoder.
## Discussion

`DecodingError.typeMismatch` if the encountered stored value is not a single value container.