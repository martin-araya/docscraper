
# init(cString:)

Creates a new string by copying the null-terminated UTF-8 data referenced by the given array.
```swift
init(cString nullTerminatedUTF8: [CChar])
```

## Parameters

 An array containing a null-terminated sequence of UTF-8 code units.
## Discussion

If `cString` contains ill-formed UTF-8 code unit sequences, this initializer replaces them with the Unicode replacement character (`"\u{FFFD}"`).
This initializer is deprecated. Use the initializer `` String.init(decoding: array, as: UTF8.self) `` instead, remembering that “\\0” is a valid character in Swift.
## Converting a C String

- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-992vo)
- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-98wra)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-2p84k)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-6kr8s)
- [init(decodingCString:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decodingcstring:as:)-8way7)
- [decodeCString(\_:as:repairingInvalidCodeUnits:)](https://docs.swift.org/latest/documentation/swift/string/decodecstring(_:as:repairinginvalidcodeunits:)-46n2p)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-472zs)