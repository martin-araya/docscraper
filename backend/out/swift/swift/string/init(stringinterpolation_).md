
# init(stringInterpolation:)

Creates a new instance from an interpolated string literal.
```swift
init(stringInterpolation: DefaultStringInterpolation)
```

## Discussion

You don’t need to call this initializer directly. It’s used by the compiler when you create a string using string interpolation. Instead, use string interpolation to create a new string by including values, literals, variables, or expressions enclosed in parentheses, prefixed by a backslash (`\(`…`)`).
```swift
let price = 2
let number = 3
let message = """
              If one cookie costs \(price) dollars, \
              \(number) cookies cost \(price * number) dollars.
              """
print(message)
// Prints "If one cookie costs 2 dollars, 3 cookies cost 6 dollars."
```

## Infrequently Used Functionality

- [index(of:)](https://docs.swift.org/latest/documentation/swift/string/index(of:))
- [init(stringLiteral:)](https://docs.swift.org/latest/documentation/swift/string/init(stringliteral:))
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