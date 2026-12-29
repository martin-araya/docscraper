
# init(from:)

Creates a new dictionary by decoding from the given decoder.
```swift
init(from decoder: any Decoder) throws
```

## Parameters

The decoder to read data from.
## Discussion

This initializer throws an error if reading from the decoder fails, or if the data read is corrupted or otherwise invalid.
## Encoding and Decoding

- [encode(to:)](https://docs.swift.org/latest/documentation/swift/dictionary/encode(to:))