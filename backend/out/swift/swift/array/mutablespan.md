
# mutableSpan

A mutable span over the elements of this array.
```swift
var mutableSpan: MutableSpan<Element> { mutating get }
```

## Return Value

A `MutableSpan` over the elements of this array.
## Discussion

O(1) when the array’s storage is uniquely referenced, O(*n*) otherwise.
## Working with Spans

- [span](https://docs.swift.org/latest/documentation/swift/array/span)