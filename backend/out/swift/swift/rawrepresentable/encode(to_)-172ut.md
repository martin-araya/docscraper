
# encode(to:)

Encodes this value into the given encoder, when the type’s `RawValue` is `Int128`.
```swift
func encode(to encoder: any Encoder) throws
```

## Parameters

The encoder to write data to.
## Discussion

This function throws an error if any values are invalid for the given encoder’s format.