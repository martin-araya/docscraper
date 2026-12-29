
# utf8CString

A contiguously stored null-terminated UTF-8 representation of the string.
```swift
var utf8CString: ContiguousArray<CChar> { get }
```

## Discussion

To access the underlying memory, invoke `withUnsafeBufferPointer` on the array.
```swift
let s = "Hello!"
let bytes = s.utf8CString
print(bytes)
// Prints "[72, 101, 108, 108, 111, 33, 0]"

bytes.withUnsafeBufferPointer { ptr in
    print(strlen(ptr.baseAddress!))
}
// Prints "6"
```

## Getting C Strings

- [withCString(\_:)](https://docs.swift.org/latest/documentation/swift/string/withcstring(_:))
- [withCString(encodedAs:\_:)](https://docs.swift.org/latest/documentation/swift/string/withcstring(encodedas:_:))