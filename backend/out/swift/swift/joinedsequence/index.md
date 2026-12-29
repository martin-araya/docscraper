
# JoinedSequence

A sequence that presents the elements of a base sequence of sequences concatenated using a given separator.
```swift
@frozen struct JoinedSequence<Base> where Base : Sequence, Base.Element : Sequence
```

## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Wrappers for Algorithms

- [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference)
- [DropFirstSequence](https://docs.swift.org/latest/documentation/swift/dropfirstsequence)
- [DropWhileSequence](https://docs.swift.org/latest/documentation/swift/dropwhilesequence)
- [EnumeratedSequence](https://docs.swift.org/latest/documentation/swift/enumeratedsequence)
- [FlattenCollection](https://docs.swift.org/latest/documentation/swift/flattencollection)
- [FlattenSequence](https://docs.swift.org/latest/documentation/swift/flattensequence)
- [PrefixSequence](https://docs.swift.org/latest/documentation/swift/prefixsequence)
- [Repeated](https://docs.swift.org/latest/documentation/swift/repeated)
- [ReversedCollection](https://docs.swift.org/latest/documentation/swift/reversedcollection)
- [StrideTo](https://docs.swift.org/latest/documentation/swift/strideto)
- [StrideThrough](https://docs.swift.org/latest/documentation/swift/stridethrough)
- [UnfoldSequence](https://docs.swift.org/latest/documentation/swift/unfoldsequence)
- [Zip2Sequence](https://docs.swift.org/latest/documentation/swift/zip2sequence)