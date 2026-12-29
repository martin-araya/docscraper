
# init(copying:)

Creates a new string, copying the specified code units.
```swift
init(copying codeUnits: UTF8Span)
```

## Discussion

This initializer skips UTF-8 validation because `codeUnits` must contain valid UTF-8.
O(n)
## Creating a String from Unicode Data

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8ay23)
- [init(validatingUTF8:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingutf8:)-208fn)
- [init(validating:as:)](https://docs.swift.org/latest/documentation/swift/string/init(validating:as:)-84qr9)
- [init(validating:as:)](https://docs.swift.org/latest/documentation/swift/string/init(validating:as:)-5cw2c)
- [init(decoding:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decoding:as:))