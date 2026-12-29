
# init(decodingCString:as:)

Creates a new string by copying the null-terminated sequence of code units referenced by the given array.
```swift
init<Encoding>(decodingCString nullTerminatedCodeUnits: [Encoding.CodeUnit], as encoding: Encoding.Type) where Encoding : _UnicodeEncoding
```

## Parameters

An array containing a null-terminated sequence of code units encoded in `encoding`.
The encoding in which the code units should be interpreted.
## Discussion

If `nullTerminatedCodeUnits` contains ill-formed code unit sequences, this initializer replaces them with the Unicode replacement character (`"\u{FFFD}"`).
This initializer is deprecated. Use the initializer `` String.init(decoding: array, as: Encoding.self) `` instead, remembering that “\\0” is a valid character in Swift.
## Converting a C String

- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-992vo)
- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-98wra)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-2p84k)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-6kr8s)
- [decodeCString(\_:as:repairingInvalidCodeUnits:)](https://docs.swift.org/latest/documentation/swift/string/decodecstring(_:as:repairinginvalidcodeunits:)-46n2p)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-472zs)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-54awj)