
# formIndex(\_:offsetBy:)

Offsets the given index by the specified distance.
```swift
func formIndex(_ i: inout Self.Index, offsetBy distance: Int)
```

## Parameters

A valid index of the collection.
The distance to offset `i`. `distance` must not be negative unless the collection conforms to the `BidirectionalCollection` protocol.
## Discussion

The value passed as `distance` must not offset `i` beyond the bounds of the collection.
O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*k*), where *k* is the absolute value of `distance`.