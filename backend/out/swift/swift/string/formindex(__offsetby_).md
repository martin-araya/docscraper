
# formIndex(\_:offsetBy:)

Offsets the given index by the specified distance.
```swift
func formIndex(_ i: inout Index, offsetBy distance: Int)
```

## Parameters

A valid index of the collection.
The distance to offset `i`. `distance` must not be negative unless the collection conforms to the `BidirectionalCollection` protocol.
## Discussion

The value passed as `distance` must not offset `i` beyond the bounds of the collection.
O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*k*), where *k* is the absolute value of `distance`.
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/string/startindex)
- [endIndex](https://docs.swift.org/latest/documentation/swift/string/endindex)
- [index(after:)](https://docs.swift.org/latest/documentation/swift/string/index(after:))
- [formIndex(after:)](https://docs.swift.org/latest/documentation/swift/string/formindex(after:))
- [index(before:)](https://docs.swift.org/latest/documentation/swift/string/index(before:))
- [formIndex(before:)](https://docs.swift.org/latest/documentation/swift/string/formindex(before:))
- [index(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/string/index(_:offsetby:))
- [index(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/string/index(_:offsetby:limitedby:))
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:limitedby:))
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/string/distance(from:to:))
- [indices](https://docs.swift.org/latest/documentation/swift/string/indices)