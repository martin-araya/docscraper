
# ReversedCollection

A collection that presents the elements of its base collection in reverse order.
```swift
@frozen struct ReversedCollection<Base> where Base : BidirectionalCollection
```

## Overview

This type is the result of `x.reversed()` where `x` is a collection having bidirectional indices.
The `reversed()` method is always lazy when applied to a collection with bidirectional indices, but does not implicitly confer laziness on algorithms applied to its result.  In other words, for ordinary collections `c` having bidirectional indices:
- `c.reversed()` does not create new storage
- `c.reversed().map(f)` maps eagerly and returns a new array
- `c.lazy.reversed().map(f)` maps lazily and returns a `LazyMapCollection`

## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [LazySequenceProtocol](https://docs.swift.org/latest/documentation/swift/lazysequenceprotocol) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Wrappers for Algorithms

- [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference)
- [DropFirstSequence](https://docs.swift.org/latest/documentation/swift/dropfirstsequence)
- [DropWhileSequence](https://docs.swift.org/latest/documentation/swift/dropwhilesequence)
- [EnumeratedSequence](https://docs.swift.org/latest/documentation/swift/enumeratedsequence)
- [FlattenCollection](https://docs.swift.org/latest/documentation/swift/flattencollection)
- [FlattenSequence](https://docs.swift.org/latest/documentation/swift/flattensequence)
- [JoinedSequence](https://docs.swift.org/latest/documentation/swift/joinedsequence)
- [PrefixSequence](https://docs.swift.org/latest/documentation/swift/prefixsequence)
- [Repeated](https://docs.swift.org/latest/documentation/swift/repeated)
- [StrideTo](https://docs.swift.org/latest/documentation/swift/strideto)
- [StrideThrough](https://docs.swift.org/latest/documentation/swift/stridethrough)
- [UnfoldSequence](https://docs.swift.org/latest/documentation/swift/unfoldsequence)
- [Zip2Sequence](https://docs.swift.org/latest/documentation/swift/zip2sequence)