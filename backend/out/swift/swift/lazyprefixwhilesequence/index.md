
# LazyPrefixWhileSequence

A sequence whose elements consist of the initial consecutive elements of some base sequence that satisfy a given predicate.
```swift
@frozen struct LazyPrefixWhileSequence<Base> where Base : Sequence
```

## Overview

When `LazyPrefixWhileSequence` wraps a collection type, the performance of accessing `endIndex` depends on how many elements satisfy the predicate at the start of the collection, and might not offer the usual performance given by the `Collection` protocol. Accessing `endIndex`, the `last` property, or calling methods that depend on moving indices might not have the documented complexity.
## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [LazyCollectionProtocol](https://docs.swift.org/latest/documentation/swift/lazycollectionprotocol) · [LazySequenceProtocol](https://docs.swift.org/latest/documentation/swift/lazysequenceprotocol) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Lazy Wrappers

- [LazySequence](https://docs.swift.org/latest/documentation/swift/lazysequence)
- [LazyMapSequence](https://docs.swift.org/latest/documentation/swift/lazymapsequence)
- [LazyFilterSequence](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence)
- [LazyDropWhileSequence](https://docs.swift.org/latest/documentation/swift/lazydropwhilesequence)
- [LazyCollection](https://docs.swift.org/latest/documentation/swift/lazycollection)
- [LazyDropWhileCollection](https://docs.swift.org/latest/documentation/swift/lazydropwhilecollection)
- [LazyFilterCollection](https://docs.swift.org/latest/documentation/swift/lazyfiltercollection)
- [LazyMapCollection](https://docs.swift.org/latest/documentation/swift/lazymapcollection)
- [LazyPrefixWhileCollection](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilecollection)