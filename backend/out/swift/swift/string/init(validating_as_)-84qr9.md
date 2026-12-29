
# init(validating:as:)

Creates a new string by copying and validating the sequence of code units passed in, according to the specified encoding.
```swift
init?<Encoding>(validating codeUnits: some Sequence<Encoding.CodeUnit>, as encoding: Encoding.Type) where Encoding : _UnicodeEncoding
```

## Parameters

A sequence of code units that encode a `String`
A conformer to `Unicode.Encoding` to be used to decode `codeUnits`.
## Discussion

This initializer does not try to repair ill-formed code unit sequences. If any are found, the result of the initializer is `nil`.
The following example calls this initializer with the contents of two different arrays—first with a well-formed UTF-8 code unit sequence and then with an ill-formed UTF-16 code unit sequence.
```swift
let validUTF8: [UInt8] = [67, 97, 0, 102, 195, 169]
let valid = String(validating: validUTF8, as: UTF8.self)
print(valid ?? "nil")
// Prints "Café"

let invalidUTF16: [UInt16] = [0x41, 0x42, 0xd801]
let invalid = String(validating: invalidUTF16, as: UTF16.self)
print(invalid ?? "nil")
// Prints "nil"
```

## Creating a String from Unicode Data

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8ay23)
- [init(validatingUTF8:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingutf8:)-208fn)
- [init(validating:as:)](https://docs.swift.org/latest/documentation/swift/string/init(validating:as:)-5cw2c)
- [init(decoding:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decoding:as:))
- [init(copying:)](https://docs.swift.org/latest/documentation/swift/string/init(copying:))