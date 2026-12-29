
# prefix(while:)

Returns a subsequence containing the initial elements until `predicate` returns `false` and skipping the remaining elements.
```swift
func prefix(while predicate: (Element) throws -> Bool) rethrows -> SubSequence
```

## Parameters

A closure that takes an element of the sequence as its argument and returns `true` if the element should be included or `false` if it should be excluded. Once the predicate returns `false` it will not be called again.
## Discussion

O(*n*), where *n* is the length of the collection.
## Getting Substrings

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-2so14)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4h7s3)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4al9c)
- [prefix(\_:)](https://docs.swift.org/latest/documentation/swift/string/prefix(_:))
- [prefix(through:)](https://docs.swift.org/latest/documentation/swift/string/prefix(through:))
- [prefix(upTo:)](https://docs.swift.org/latest/documentation/swift/string/prefix(upto:))
- [suffix(\_:)](https://docs.swift.org/latest/documentation/swift/string/suffix(_:))
- [suffix(from:)](https://docs.swift.org/latest/documentation/swift/string/suffix(from:))