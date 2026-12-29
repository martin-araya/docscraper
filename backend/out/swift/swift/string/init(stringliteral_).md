
# init(stringLiteral:)

Creates an instance initialized to the given string value.
```swift
init(stringLiteral value: String)
```

## Discussion

Do not call this initializer directly. It is used by the compiler when you initialize a string using a string literal. For example:
```swift
let nextStop = "Clark & Lake"
```

This assignment to the `nextStop` constant calls this string literal initializer behind the scenes.
## Infrequently Used Functionality

- [index(of:)](https://docs.swift.org/latest/documentation/swift/string/index(of:))
- [init(stringInterpolation:)](https://docs.swift.org/latest/documentation/swift/string/init(stringinterpolation:))
- [init(unicodeScalarLiteral:)](https://docs.swift.org/latest/documentation/swift/string/init(unicodescalarliteral:))
- [init(extendedGraphemeClusterLiteral:)](https://docs.swift.org/latest/documentation/swift/string/init(extendedgraphemeclusterliteral:))
- [customPlaygroundQuickLook](https://docs.swift.org/latest/documentation/swift/string/customplaygroundquicklook)
- [withContiguousStorageIfAvailable(\_:)](https://docs.swift.org/latest/documentation/swift/string/withcontiguousstorageifavailable(_:))
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-1gatt)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-295hy)
- [init(cString:)](https://docs.swift.org/latest/documentation/swift/string/init(cstring:)-cgw2)
- [init(decodingCString:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decodingcstring:as:)-2zmjc)
- [init(decodingCString:as:)](https://docs.swift.org/latest/documentation/swift/string/init(decodingcstring:as:)-534rp)
- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-1x5p0)
- [init(validatingCString:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingcstring:)-7gjlg)
- [String.IndexDistance](https://docs.swift.org/latest/documentation/swift/string/indexdistance)
- [decodeCString(\_:as:repairingInvalidCodeUnits:)](https://docs.swift.org/latest/documentation/swift/string/decodecstring(_:as:repairinginvalidcodeunits:)-2l7u6)