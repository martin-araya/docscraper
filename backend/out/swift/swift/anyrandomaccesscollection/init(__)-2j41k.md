
# init(\_:)

Creates an `AnyRandomAccessCollection` having the same underlying collection as `other`.
```swift
init?(_ other: AnyBidirectionalCollection<Element>)
```

## Discussion

If the underlying collection stored by `other` does not satisfy `RandomAccessCollection`, the result is `nil`.
O(1)