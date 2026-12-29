
# index(before:)

A value less than or equal to the number of elements in the collection.
```swift
func index(before i: Index) -> Index
```

## Discussion

O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*n*), where *n* is the length of the collection.