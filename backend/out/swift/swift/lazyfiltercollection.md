
# LazyFilterCollection

A lazy `Collection` wrapper that includes the elements of an underlying collection that satisfy a predicate.
```swift
typealias LazyFilterCollection<T> = LazyFilterSequence<T> where T : Collection
```

## Discussion

The performance of accessing `startIndex`, `first`, any methods that depend on `startIndex`, or of advancing an index depends on how sparsely the filtering predicate is satisfied, and may not offer the usual performance given by `Collection`. Be aware, therefore, that general operations on `LazyFilterCollection` instances may not have the documented complexity.
## Lazy Wrappers

- [LazySequence](https://docs.swift.org/latest/documentation/swift/lazysequence)
- [LazyMapSequence](https://docs.swift.org/latest/documentation/swift/lazymapsequence)
- [LazyFilterSequence](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence)
- [LazyPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence)
- [LazyDropWhileSequence](https://docs.swift.org/latest/documentation/swift/lazydropwhilesequence)
- [LazyCollection](https://docs.swift.org/latest/documentation/swift/lazycollection)
- [LazyDropWhileCollection](https://docs.swift.org/latest/documentation/swift/lazydropwhilecollection)
- [LazyMapCollection](https://docs.swift.org/latest/documentation/swift/lazymapcollection)
- [LazyPrefixWhileCollection](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilecollection)