
# next()

Produces the next element in the map sequence.
```swift
mutating func next() async rethrows -> Transformed?
```

## Discussion

This iterator calls `next()` on its base iterator; if this call returns `nil`, `next()` returns `nil`. Otherwise, `next()` returns the result of calling the transforming closure on the received element.