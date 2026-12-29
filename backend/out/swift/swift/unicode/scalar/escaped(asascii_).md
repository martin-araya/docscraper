
# escaped(asASCII:)

Returns a string representation of the Unicode scalar.
```swift
func escaped(asASCII forceASCII: Bool) -> String
```

## Parameters

Pass `true` if you need the result to use only ASCII characters; otherwise, pass `false`.
## Return Value

A string representation of the scalar.
## Discussion

Scalar values representing characters that are normally unprintable or that otherwise require escaping are escaped with a backslash.
```swift
let tab = Unicode.Scalar(9)!
print(tab)
// Prints " "
print(tab.escaped(asASCII: false))
// Prints "\t"
```

When the `forceASCII` parameter is `true`, a `Unicode.Scalar` instance with a value greater than 127 is represented using an escaped numeric value; otherwise, non-ASCII characters are represented using their typical string value.
```swift
let bap = Unicode.Scalar(48165)!
print(bap.escaped(asASCII: false))
// Prints "밥"
print(bap.escaped(asASCII: true))
// Prints "\u{BC25}"
```

## Printing and Displaying a Scalar

- [description](https://docs.swift.org/latest/documentation/swift/unicode/scalar/description)
- [write(to:)](https://docs.swift.org/latest/documentation/swift/unicode/scalar/write(to:))
- [utf16](https://docs.swift.org/latest/documentation/swift/unicode/scalar/utf16)
- [Unicode.Scalar.UTF16View](https://docs.swift.org/latest/documentation/swift/unicode/scalar/utf16view)
- [debugDescription](https://docs.swift.org/latest/documentation/swift/unicode/scalar/debugdescription)
- [customMirror](https://docs.swift.org/latest/documentation/swift/unicode/scalar/custommirror)
- [customPlaygroundQuickLook](https://docs.swift.org/latest/documentation/swift/unicode/scalar/customplaygroundquicklook)