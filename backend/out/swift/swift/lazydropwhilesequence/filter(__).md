
# filter(\_:)

Returns the elements of `self` that satisfy `isIncluded`.
```swift
func filter(_ isIncluded: @escaping (Elements.Element) -> Bool) -> LazyFilterSequence<Self.Elements>
```

## Discussion

The elements of the result are computed on-demand, as the result is used. No buffering storage is allocated and each traversal step invokes `predicate` on one or more underlying elements.