
# init(cString:)

Creates a new string by copying the null-terminated UTF-8 data referenced by the given pointer.
```swift
init(cString nullTerminatedUTF8: UnsafePointer<CChar>)
```

## Parameters

 A pointer to a null-terminated sequence of UTF-8 code units.
## Discussion

If `cString` contains ill-formed UTF-8 code unit sequences, this initializer replaces them with the Unicode replacement character (`"\u{FFFD}"`).
The following example calls this initializer with pointers to the contents of two different `CChar` arrays—the first with well-formed UTF-8 code unit sequences and the second with an ill-formed sequence at the end.
```swift
let validUTF8: [CChar] = [67, 97, 102, -61, -87, 0]
validUTF8.withUnsafeBufferPointer { ptr in
    let s = String(cString: ptr.baseAddress!)
    print(s)
}
// Prints "Café"

let invalidUTF8: [CChar] = [67, 97, 102, -61, 0]
invalidUTF8.withUnsafeBufferPointer { ptr in
    let s = String(cString: ptr.baseAddress!)
    print(s)
}
// Prints "Caf�"
```

## Converting a C String

- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-992vo)
- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-98wra)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-6kr8s)
- [init(decodingCString:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decodingcstring:as:)-8way7)
- [decodeCString(\_:as:repairingInvalidCodeUnits:)](https://docs.swift.org/latest/documentation/swift/string/decodecstring(_:as:repairinginvalidcodeunits:)-46n2p)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-472zs)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-54awj)