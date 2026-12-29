
# init(decoding:as:)

Creates a string from the given Unicode code units in the specified encoding.
```swift
init<C, Encoding>(decoding codeUnits: C, as sourceEncoding: Encoding.Type) where C : Collection, Encoding : _UnicodeEncoding, C.Element == Encoding.CodeUnit
```

## Parameters

A collection of code units encoded in the encoding specified in `sourceEncoding`.
The encoding in which `codeUnits` should be interpreted.
## Creating a String from Unicode Data

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8ay23)
- [init(validatingUTF8:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingutf8:)-208fn)
- [init(validating:as:)](https://docs.swift.org/latest/documentation/swift/string/init(validating:as:)-84qr9)
- [init(validating:as:)](https://docs.swift.org/latest/documentation/swift/string/init(validating:as:)-5cw2c)
- [init(copying:)](https://docs.swift.org/latest/documentation/swift/string/init(copying:))