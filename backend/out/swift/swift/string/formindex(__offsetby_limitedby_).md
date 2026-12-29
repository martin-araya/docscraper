
# formIndex(\_:offsetBy:limitedBy:)

Offsets the given index by the specified distance, or so that it equals the given limiting index.
```swift
func formIndex(_ i: inout Index, offsetBy distance: Int, limitedBy limit: Index) -> Bool
```

## Parameters

A valid index of the collection.
The distance to offset `i`. `distance` must not be negative unless the collection conforms to the `BidirectionalCollection` protocol.
A valid index of the collection to use as a limit. If `` distance > 0 ``, a limit that is less than `i` has no effect. Likewise, if `` distance < 0 ``, a limit that is greater than `i` has no effect.
## Return Value

`true` if `i` has been offset by exactly `distance` steps without going beyond `limit`; otherwise, `false`. When the return value is `false`, the value of `i` is equal to `limit`.
## Discussion

The value passed as `distance` must not offset `i` beyond the bounds of the collection, unless the index passed as `limit` prevents offsetting beyond those bounds.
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
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/string/formindex(_:offsetby:))
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/string/distance(from:to:))
- [indices](https://docs.swift.org/latest/documentation/swift/string/indices)