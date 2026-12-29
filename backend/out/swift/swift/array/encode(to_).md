
# encode(to:)

Encodes the elements of this array into the given encoder in an unkeyed container.
```swift
func encode(to encoder: any Encoder) throws
```

## Parameters

The encoder to write data to.
## Discussion

This function throws an error if any values are invalid for the given encoder’s format.
## Encoding and Decoding

- [init(from:)](https://docs.swift.org/latest/documentation/swift/array/init(from:))