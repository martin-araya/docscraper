
# AnyIterator

A type-erased iterator of `Element`.
```swift
@frozen struct AnyIterator<Element>
```

## Overview

This iterator forwards its `next()` method to an arbitrary underlying iterator having the same `Element` type, hiding the specifics of the underlying `IteratorProtocol`.
## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [IteratorProtocol](https://docs.swift.org/latest/documentation/swift/iteratorprotocol) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Type-Erasing Wrappers

- [AnySequence](https://docs.swift.org/latest/documentation/swift/anysequence)
- [AnyCollection](https://docs.swift.org/latest/documentation/swift/anycollection)
- [AnyBidirectionalCollection](https://docs.swift.org/latest/documentation/swift/anybidirectionalcollection)
- [AnyRandomAccessCollection](https://docs.swift.org/latest/documentation/swift/anyrandomaccesscollection)
- [AnyIndex](https://docs.swift.org/latest/documentation/swift/anyindex)
- [AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable)