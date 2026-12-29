
# init(\_:)

Creates a String having the given content.
```swift
init?(_ codeUnits: Substring.UTF8View)
```

## Discussion

If `codeUnits` is an ill-formed code unit sequence, the result is `nil`.
O(N), where N is the length of the resulting `String`’s UTF-8 representation.
## Working with String Views

- [unicodeScalars](https://docs.swift.org/latest/documentation/swift/string/unicodescalars)
- [String.UnicodeScalarIndex](https://docs.swift.org/latest/documentation/swift/string/unicodescalarindex)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-2t931)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-11jx3)
- [utf16](https://docs.swift.org/latest/documentation/swift/string/utf16)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-wbcx)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-expd)
- [utf8](https://docs.swift.org/latest/documentation/swift/string/utf8)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-6sprj)