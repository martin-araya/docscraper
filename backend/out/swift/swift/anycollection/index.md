
# AnyCollection

A type-erased wrapper over any collection with indices that support forward traversal.
```swift
@frozen struct AnyCollection<Element>
```

## Overview

An `AnyCollection` instance forwards its operations to a base collection having the same `Element` type, hiding the specifics of the underlying collection.
## Conforms To

[Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Type-Erasing Wrappers

- [AnySequence](https://docs.swift.org/latest/documentation/swift/anysequence)
- [AnyBidirectionalCollection](https://docs.swift.org/latest/documentation/swift/anybidirectionalcollection)
- [AnyRandomAccessCollection](https://docs.swift.org/latest/documentation/swift/anyrandomaccesscollection)
- [AnyIterator](https://docs.swift.org/latest/documentation/swift/anyiterator)
- [AnyIndex](https://docs.swift.org/latest/documentation/swift/anyindex)
- [AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable)