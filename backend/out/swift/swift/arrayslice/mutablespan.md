
# mutableSpan

A mutable span over the elements of this array slice.
```swift
var mutableSpan: MutableSpan<Element> { mutating get }
```

## Return Value

A `MutableSpan` over the elements of this array.
## Discussion

O(1) when the array’s storage is uniquely referenced, O(*n*) otherwise.