
# init(cString:)

Creates a new string by copying the null-terminated UTF-8 data referenced by the given pointer.
```swift
init(cString nullTerminatedUTF8: UnsafePointer<UInt8>)
```

## Parameters

 A pointer to a null-terminated sequence of UTF-8 code units.
## Discussion

This is identical to `` init(cString: UnsafePointer<CChar>) `` but operates on an unsigned sequence of bytes.
## Converting a C String

- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-992vo)
- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-98wra)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-2p84k)
- [init(decodingCString:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decodingcstring:as:)-8way7)
- [decodeCString(\_:as:repairingInvalidCodeUnits:)](https://docs.swift.org/latest/documentation/swift/string/decodecstring(_:as:repairinginvalidcodeunits:)-46n2p)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-472zs)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-54awj)