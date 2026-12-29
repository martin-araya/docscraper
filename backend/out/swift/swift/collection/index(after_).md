
# index(after:)

Returns the position immediately after the given index.
```swift
func index(after i: Index) -> Index
```

## Parameters

A valid index of the collection. `i` must be less than `endIndex`.
## Return Value

The index value immediately after `i`.
## Discussion

The successor of an index must be well defined. For an index `i` into a collection `c`, calling `` c.index(after: i) `` returns the same index every time.
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/collection/startindex)
- [endIndex](https://docs.swift.org/latest/documentation/swift/collection/endindex)
- [indices](https://docs.swift.org/latest/documentation/swift/collection/indices-9kkbf)
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/collection/formindex(_:offsetby:)-393pr)
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/collection/formindex(_:offsetby:limitedby:)-6jwra)