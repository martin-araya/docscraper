
# encode(to:)

Encodes this value into the given encoder.
```swift
func encode(to encoder: any Encoder) throws
```

## Parameters

The encoder to write data to.
## Discussion

This function throws an error if any values are invalid for the given encoder’s format.
## Encoding and Decoding Values

- [init(from:)](https://docs.swift.org/latest/documentation/swift/double/init(from:))