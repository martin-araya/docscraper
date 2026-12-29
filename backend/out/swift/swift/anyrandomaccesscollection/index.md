
# AnyRandomAccessCollection

A type-erased wrapper over any collection with indices that support random access traversal.
```swift
@frozen struct AnyRandomAccessCollection<Element>
```

## Overview

An `AnyRandomAccessCollection` instance forwards its operations to a base collection having the same `Element` type, hiding the specifics of the underlying collection.
## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Type-Erasing Wrappers

- [AnySequence](https://docs.swift.org/latest/documentation/swift/anysequence)
- [AnyCollection](https://docs.swift.org/latest/documentation/swift/anycollection)
- [AnyBidirectionalCollection](https://docs.swift.org/latest/documentation/swift/anybidirectionalcollection)
- [AnyIterator](https://docs.swift.org/latest/documentation/swift/anyiterator)
- [AnyIndex](https://docs.swift.org/latest/documentation/swift/anyindex)
- [AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable)