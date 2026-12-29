
# PrefixSequence

A sequence that only consumes up to `n` elements from an underlying `Base` iterator.
```swift
@frozen struct PrefixSequence<Base> where Base : Sequence
```

## Overview

The underlying iterator’s sequence may be infinite.
## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Wrappers for Algorithms

- [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference)
- [DropFirstSequence](https://docs.swift.org/latest/documentation/swift/dropfirstsequence)
- [DropWhileSequence](https://docs.swift.org/latest/documentation/swift/dropwhilesequence)
- [EnumeratedSequence](https://docs.swift.org/latest/documentation/swift/enumeratedsequence)
- [FlattenCollection](https://docs.swift.org/latest/documentation/swift/flattencollection)
- [FlattenSequence](https://docs.swift.org/latest/documentation/swift/flattensequence)
- [JoinedSequence](https://docs.swift.org/latest/documentation/swift/joinedsequence)
- [Repeated](https://docs.swift.org/latest/documentation/swift/repeated)
- [ReversedCollection](https://docs.swift.org/latest/documentation/swift/reversedcollection)
- [StrideTo](https://docs.swift.org/latest/documentation/swift/strideto)
- [StrideThrough](https://docs.swift.org/latest/documentation/swift/stridethrough)
- [UnfoldSequence](https://docs.swift.org/latest/documentation/swift/unfoldsequence)
- [Zip2Sequence](https://docs.swift.org/latest/documentation/swift/zip2sequence)