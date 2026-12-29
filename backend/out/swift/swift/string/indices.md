
# indices

The indices that are valid for subscripting the collection, in ascending order.
```swift
var indices: DefaultIndices<Self> { get }
```

## Discussion

A collection’s `indices` property can hold a strong reference to the collection itself, causing the collection to be non-uniquely referenced. If you mutate the collection while iterating over its indices, a strong reference can cause an unexpected copy of the collection. To avoid the unexpected copy, use the `index(after:)` method starting with `startIndex` to produce indices instead.
```swift
var c = MyFancyCollection([10, 20, 30, 40, 50])
var i = c.startIndex
while i != c.endIndex {
    c[i] /= 5
    i = c.index(after: i)
}
// c == MyFancyCollection([2, 4, 6, 8, 10])
```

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
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/string/distance(from:to:))