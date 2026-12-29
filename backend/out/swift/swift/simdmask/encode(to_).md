
# encode(to:)

Encodes the scalars of this vector into the given encoder in an unkeyed container.
```swift
func encode(to encoder: Encoder) throws
```

## Parameters

The encoder to write data to.
## Discussion

This function throws an error if any values are invalid for the given encoder’s format.