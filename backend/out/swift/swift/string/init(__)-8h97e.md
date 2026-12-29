
# init(\_:)

Creates a String having the same content as the given C++ wide character string.
```swift
init(_ cxxWString: std.wstring)
```

## Discussion

Note that the definition of a wide character differs across platforms: it is UTF-16 on Windows but UTF-32 on other platforms.
If `cxxString` contains ill-formed UTF code unit sequences, this initializer replaces them with the Unicode replacement character (`"\u{FFFD}"`).
O(*n*), where *n* is the number of wide characters in the C++ string.
## Converting a C++ String

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-4bhtc)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-753pq)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-779lt)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-7i93e)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-871md)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-lk68)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-p219)