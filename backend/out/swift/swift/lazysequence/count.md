
# count

Returns the number of elements.
```swift
var count: Int { get }
```

## Discussion

To check whether a collection is empty, use its `isEmpty` property instead of comparing `count` to zero. Unless the collection guarantees random-access performance, calculating `count` can be an O(*n*) operation.
O(1) if `Self` conforms to `RandomAccessCollection`; O(*n*) otherwise.