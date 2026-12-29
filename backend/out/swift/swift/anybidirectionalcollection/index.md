
# AnyBidirectionalCollection

A type-erased wrapper over any collection with indices that support bidirectional traversal.
```swift
@frozen struct AnyBidirectionalCollection<Element>
```

## Overview

An `AnyBidirectionalCollection` instance forwards its operations to a base collection having the same `Element` type, hiding the specifics of the underlying collection.
## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Type-Erasing Wrappers

- [AnySequence](https://docs.swift.org/latest/documentation/swift/anysequence)
- [AnyCollection](https://docs.swift.org/latest/documentation/swift/anycollection)
- [AnyRandomAccessCollection](https://docs.swift.org/latest/documentation/swift/anyrandomaccesscollection)
- [AnyIterator](https://docs.swift.org/latest/documentation/swift/anyiterator)
- [AnyIndex](https://docs.swift.org/latest/documentation/swift/anyindex)
- [AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable)