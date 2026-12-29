
# AnySequence

A type-erased sequence.
```swift
@frozen struct AnySequence<Element>
```

## Overview

An instance of `AnySequence` forwards its operations to an underlying base sequence having the same `Element` type, hiding the specifics of the underlying sequence.
## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Type-Erasing Wrappers

- [AnyCollection](https://docs.swift.org/latest/documentation/swift/anycollection)
- [AnyBidirectionalCollection](https://docs.swift.org/latest/documentation/swift/anybidirectionalcollection)
- [AnyRandomAccessCollection](https://docs.swift.org/latest/documentation/swift/anyrandomaccesscollection)
- [AnyIterator](https://docs.swift.org/latest/documentation/swift/anyiterator)
- [AnyIndex](https://docs.swift.org/latest/documentation/swift/anyindex)
- [AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable)