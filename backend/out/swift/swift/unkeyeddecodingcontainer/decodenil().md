
# decodeNil()

Decodes a null value.
```swift
mutating func decodeNil() throws -> Bool
```

## Return Value

Whether the encountered value was null.
## Discussion

If the value is not null, does not increment currentIndex.
`DecodingError.valueNotFound` if there are no more values to decode.