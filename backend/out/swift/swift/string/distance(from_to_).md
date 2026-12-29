
# distance(from:to:)

Returns the distance between two indices.
```swift
func distance(from start: Index, to end: Index) -> Int
```

## Parameters

A valid index of the collection.
Another valid index of the collection. If `end` is equal to `start`, the result is zero.
## Return Value

The distance between `start` and `end`.
## Discussion

O(*n*), where *n* is the resulting distance.
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/string/startindex)
- [endIndex](https://docs.swift.org/latest/documentation/swift/string/endindex)
- [index(after:)](https://docs.swift.org/latest/documentation/swift/string/index(after:))
- [formIndex(after:)](https://docs.swift.org/latest/documentation/swift/string/formindex(after:))
- [index(before:)](https://docs.swift.org/latest/documentation/swift/string/index(before:))
- [formIndex(before:)](https://docs.swift.org/latest/documentation/swift/string/formindex(before:))
- [index(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/string/index(_:offsetby:))
- [index(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/string/index(_:offsetby:limitedby:))
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:))
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:limitedby:))
- [indices](https://docs.swift.org/latest/documentation/swift/string/indices)