
# LazyDropWhileCollection

A lazy wrapper that includes the elements of an underlying collection after any initial consecutive elements that satisfy a predicate.
```swift
typealias LazyDropWhileCollection<T> = LazyDropWhileSequence<T> where T : Collection
```

## Discussion

The performance of accessing `startIndex`, `first`, or any methods that depend on `startIndex` depends on how many elements satisfy the predicate at the start of the collection, and may not offer the usual performance given by the `Collection` protocol. Be aware, therefore, that general operations on lazy collections may not have the documented complexity.
## Lazy Wrappers

- [LazySequence](https://docs.swift.org/latest/documentation/swift/lazysequence)
- [LazyMapSequence](https://docs.swift.org/latest/documentation/swift/lazymapsequence)
- [LazyFilterSequence](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence)
- [LazyPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence)
- [LazyDropWhileSequence](https://docs.swift.org/latest/documentation/swift/lazydropwhilesequence)
- [LazyCollection](https://docs.swift.org/latest/documentation/swift/lazycollection)
- [LazyFilterCollection](https://docs.swift.org/latest/documentation/swift/lazyfiltercollection)
- [LazyMapCollection](https://docs.swift.org/latest/documentation/swift/lazymapcollection)
- [LazyPrefixWhileCollection](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilecollection)