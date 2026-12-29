
# underestimatedCount

A value less than or equal to the number of elements in the collection.
```swift
var underestimatedCount: Int { get }
```

## Discussion

O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*n*), where *n* is the length of the collection.
## Iterating Over an Array’s Elements

- [forEach(\_:)](https://docs.swift.org/latest/documentation/swift/array/foreach(_:))
- [enumerated()](https://docs.swift.org/latest/documentation/swift/array/enumerated())
- [makeIterator()](https://docs.swift.org/latest/documentation/swift/array/makeiterator())