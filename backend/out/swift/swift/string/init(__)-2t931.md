
# init(\_:)

Creates a string corresponding to the given collection of Unicode scalars.
```swift
init(_ unicodeScalars: UnicodeScalarView)
```

## Parameters

A collection of Unicode scalar values.
## Discussion

You can use this initializer to create a new string from a slice of another string’s `unicodeScalars` view.
```swift
let picnicGuest = "Deserving porcupine"
if let i = picnicGuest.unicodeScalars.firstIndex(of: " ") {
    let adjective = String(picnicGuest.unicodeScalars[..<i])
    print(adjective)
}
// Prints "Deserving"
```

The `adjective` constant is created by calling this initializer with a slice of the `picnicGuest.unicodeScalars` view.
## Working with String Views

- [unicodeScalars](https://docs.swift.org/latest/documentation/swift/string/unicodescalars)
- [String.UnicodeScalarIndex](https://docs.swift.org/latest/documentation/swift/string/unicodescalarindex)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-11jx3)
- [utf16](https://docs.swift.org/latest/documentation/swift/string/utf16)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-wbcx)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-expd)
- [utf8](https://docs.swift.org/latest/documentation/swift/string/utf8)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-6sprj)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-83bub)