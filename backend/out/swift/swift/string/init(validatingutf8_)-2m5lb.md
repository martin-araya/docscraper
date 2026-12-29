
# init(validatingUTF8:)

Creates a new string by copying and validating the null-terminated UTF-8 data referenced by the given array.
```swift
init?(validatingUTF8 cString: [CChar])
```

## Parameters

 An array containing a null-terminated sequence of UTF-8 code units.
## Discussion

This initializer does not try to repair ill-formed UTF-8 code unit sequences. If any are found, the result of the initializer is `nil`.
This initializer is deprecated. Use the initializer `` String.init?(validating: array, as: UTF8.self) `` instead, remembering that “\\0” is a valid character in Swift.
## Working with Paths

- [init(validatingUTF8:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingutf8:)-8awk3)
- [init(validatingUTF8:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingutf8:)-208fn)
- [init(validatingUTF8:)](https://docs.swift.org/latest/documentation/swift/string/init(validatingutf8:)-2o7g5)