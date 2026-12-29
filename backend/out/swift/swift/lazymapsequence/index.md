
# LazyMapSequence

A `Sequence` whose elements consist of those in a `Base` `Sequence` passed through a transform function returning `Element`. These elements are computed lazily, each time they’re read, by calling the transform function on a base element.
```swift
@frozen struct LazyMapSequence<Base, Element> where Base : Sequence
```

## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [LazyCollectionProtocol](https://docs.swift.org/latest/documentation/swift/lazycollectionprotocol) · [LazySequenceProtocol](https://docs.swift.org/latest/documentation/swift/lazysequenceprotocol) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Lazy Wrappers

- [LazySequence](https://docs.swift.org/latest/documentation/swift/lazysequence)
- [LazyFilterSequence](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence)
- [LazyPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence)
- [LazyDropWhileSequence](https://docs.swift.org/latest/documentation/swift/lazydropwhilesequence)
- [LazyCollection](https://docs.swift.org/latest/documentation/swift/lazycollection)
- [LazyDropWhileCollection](https://docs.swift.org/latest/documentation/swift/lazydropwhilecollection)
- [LazyFilterCollection](https://docs.swift.org/latest/documentation/swift/lazyfiltercollection)
- [LazyMapCollection](https://docs.swift.org/latest/documentation/swift/lazymapcollection)
- [LazyPrefixWhileCollection](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilecollection)