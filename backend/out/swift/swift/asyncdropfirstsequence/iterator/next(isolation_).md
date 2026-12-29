
# next(isolation:)

Produces the next element in the drop-first sequence.
```swift
mutating func next(isolation actor: isolated (any Actor)?) async throws(Failure) -> Base.Element?
```

## Discussion

Until reaching the number of elements to drop, this iterator calls `next(isolation:)` on its base iterator and discards the result. If the base iterator returns `nil`, indicating the end of the sequence, this iterator returns `nil`. After reaching the number of elements to drop, this iterator passes along the result of calling `next(isolation:)` on the base iterator.