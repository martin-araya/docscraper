
# startIndex

The position of the first element in a non-empty collection.
```swift
var startIndex: Index { get }
```

## Discussion

In an empty collection, `` startIndex == endIndex ``.
O(*n*), where *n* is the ratio between unfiltered and filtered collection counts.