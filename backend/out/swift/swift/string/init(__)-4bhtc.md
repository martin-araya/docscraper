
# init(\_:)

Creates a String having the same content as the given C++ string view.
```swift
init(_ cxxStringView: std.string_view)
```

## Discussion

If `cxxStringView` contains ill-formed UTF-8 code unit sequences, this initializer replaces them with the Unicode replacement character (`"\u{FFFD}"`).
O(*n*), where *n* is the number of bytes in the C++ string view.
## Converting a C++ String

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-753pq)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-779lt)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-7i93e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-871md)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8h97e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-lk68)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-p219)