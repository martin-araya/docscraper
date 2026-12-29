
# init(validatingUTF8:)

Creates a new string by copying and validating the null-terminated UTF-8 data referenced by the given pointer.
```swift
init?(validatingUTF8 cString: UnsafePointer<CChar>)
```

## Parameters

 A pointer to a null-terminated sequence of UTF-8 code units.
## Discussion

This initializer does not try to repair ill-formed UTF-8 code unit sequences. If any are found, the result of the initializer is `nil`.
The following example calls this initializer with pointers to the contents of two different `CChar` arrays—the first with well-formed UTF-8 code unit sequences and the second with an ill-formed sequence at the end.
```swift
let validUTF8: [CChar] = [67, 97, 102, -61, -87, 0]
validUTF8.withUnsafeBufferPointer { ptr in
    let s = String(validatingUTF8: ptr.baseAddress!)
    print(s)
}
// Prints "Optional("Café")"

let invalidUTF8: [CChar] = [67, 97, 102, -61, 0]
invalidUTF8.withUnsafeBufferPointer { ptr in
    let s = String(validatingUTF8: ptr.baseAddress!)
    print(s)
}
// Prints "nil"
```

This initializer has been renamed. Use `String.init?(validatingCString:)` instead.
## Creating a String from Unicode Data

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8ay23)
- [init(validating:as:)](https://docs.swift.org/latest/documentation/swift/string/init(validating:as:)-84qr9)
- [init(validating:as:)](https://docs.swift.org/latest/documentation/swift/string/init(validating:as:)-5cw2c)
- [init(decoding:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decoding:as:))
- [init(copying:)](https://docs.swift.org/latest/documentation/swift/string/init(copying:))