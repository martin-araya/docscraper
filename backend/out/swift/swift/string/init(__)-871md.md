
# init(\_:)

Creates a String having the same content as the given C++ UTF-32 string view.
```swift
init(_ cxxU32StringView: std.u32string_view)
```

## Discussion

If `cxxU32StringView` contains ill-formed UTF-32 code unit sequences, this initializer replaces them with the Unicode replacement character (`"\u{FFFD}"`).
O(*n*), where *n* is the number of bytes in the C++ UTF-32 string view.
## Converting a C++ String

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-4bhtc)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-753pq)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-779lt)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-7i93e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8h97e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-lk68)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-p219)