
# LazyPrefixWhileCollection

A lazy collection wrapper that includes the initial consecutive elements of an underlying collection that satisfy a predicate.
```swift
typealias LazyPrefixWhileCollection<T> = LazyPrefixWhileSequence<T> where T : Collection
```

## Discussion

The performance of accessing `endIndex` depends on how many elements satisfy the predicate at the start of the collection, and might not offer the usual performance given by the `Collection` protocol. Accessing `endIndex`, the `last` property, or calling methods that depend on moving indices might not have the documented complexity.
## Lazy Wrappers

- [LazySequence](https://docs.swift.org/latest/documentation/swift/lazysequence)
- [LazyMapSequence](https://docs.swift.org/latest/documentation/swift/lazymapsequence)
- [LazyFilterSequence](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence)
- [LazyPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence)
- [LazyDropWhileSequence](https://docs.swift.org/latest/documentation/swift/lazydropwhilesequence)
- [LazyCollection](https://docs.swift.org/latest/documentation/swift/lazycollection)
- [LazyDropWhileCollection](https://docs.swift.org/latest/documentation/swift/lazydropwhilecollection)
- [LazyFilterCollection](https://docs.swift.org/latest/documentation/swift/lazyfiltercollection)
- [LazyMapCollection](https://docs.swift.org/latest/documentation/swift/lazymapcollection)