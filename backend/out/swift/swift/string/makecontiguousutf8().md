
# makeContiguousUTF8()

If this string is not contiguous, make it so. If this mutates the string, it will invalidate any pre-existing indices.
```swift
mutating func makeContiguousUTF8()
```

## Discussion

Complexity: O(n) if non-contiguous, O(1) if already contiguous
## Working with Encodings

- [isContiguousUTF8](https://docs.swift.org/latest/documentation/swift/string/iscontiguousutf8)
- [withUTF8(\_:)](https://docs.swift.org/latest/documentation/swift/string/withutf8(_:))