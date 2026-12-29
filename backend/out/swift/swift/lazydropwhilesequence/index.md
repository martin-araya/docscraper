
# LazyDropWhileSequence

A sequence whose elements consist of the elements that follow the initial consecutive elements of some base sequence that satisfy a given predicate.
```swift
@frozen struct LazyDropWhileSequence<Base> where Base : Sequence
```

## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [LazyCollectionProtocol](https://docs.swift.org/latest/documentation/swift/lazycollectionprotocol) · [LazySequenceProtocol](https://docs.swift.org/latest/documentation/swift/lazysequenceprotocol) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Lazy Wrappers

- [LazySequence](https://docs.swift.org/latest/documentation/swift/lazysequence)
- [LazyMapSequence](https://docs.swift.org/latest/documentation/swift/lazymapsequence)
- [LazyFilterSequence](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence)
- [LazyPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence)
- [LazyCollection](https://docs.swift.org/latest/documentation/swift/lazycollection)
- [LazyDropWhileCollection](https://docs.swift.org/latest/documentation/swift/lazydropwhilecollection)
- [LazyFilterCollection](https://docs.swift.org/latest/documentation/swift/lazyfiltercollection)
- [LazyMapCollection](https://docs.swift.org/latest/documentation/swift/lazymapcollection)
- [LazyPrefixWhileCollection](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilecollection)