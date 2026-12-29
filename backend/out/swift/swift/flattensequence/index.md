
# FlattenSequence

A sequence consisting of all the elements contained in each segment contained in some `Base` sequence.
```swift
@frozen struct FlattenSequence<Base> where Base : Sequence, Base.Element : Sequence
```

## Overview

The elements of this view are a concatenation of the elements of each sequence in the base.
The `joined` method is always lazy, but does not implicitly confer laziness on algorithms applied to its result.  In other words, for ordinary sequences `s`:
- `s.joined()` does not create new storage
- `s.joined().map(f)` maps eagerly and returns a new array
- `s.lazy.joined().map(f)` maps lazily and returns a `LazyMapSequence`

## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Wrappers for Algorithms

- [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference)
- [DropFirstSequence](https://docs.swift.org/latest/documentation/swift/dropfirstsequence)
- [DropWhileSequence](https://docs.swift.org/latest/documentation/swift/dropwhilesequence)
- [EnumeratedSequence](https://docs.swift.org/latest/documentation/swift/enumeratedsequence)
- [FlattenCollection](https://docs.swift.org/latest/documentation/swift/flattencollection)
- [JoinedSequence](https://docs.swift.org/latest/documentation/swift/joinedsequence)
- [PrefixSequence](https://docs.swift.org/latest/documentation/swift/prefixsequence)
- [Repeated](https://docs.swift.org/latest/documentation/swift/repeated)
- [ReversedCollection](https://docs.swift.org/latest/documentation/swift/reversedcollection)
- [StrideTo](https://docs.swift.org/latest/documentation/swift/strideto)
- [StrideThrough](https://docs.swift.org/latest/documentation/swift/stridethrough)
- [UnfoldSequence](https://docs.swift.org/latest/documentation/swift/unfoldsequence)
- [Zip2Sequence](https://docs.swift.org/latest/documentation/swift/zip2sequence)