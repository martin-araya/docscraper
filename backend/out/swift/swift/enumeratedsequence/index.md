
# EnumeratedSequence

An enumeration of the elements of a sequence or collection.
```swift
@frozen struct EnumeratedSequence<Base> where Base : Sequence
```

## Overview

`EnumeratedSequence` is a sequence of pairs (*n*, *x*), where *n*s are consecutive `Int` values starting at zero, and *x*s are the elements of a base sequence.
To create an instance of `EnumeratedSequence`, call `enumerated()` on a sequence or collection. The following example enumerates the elements of an array.
```swift
var s = ["foo", "bar"].enumerated()
for (n, x) in s {
    print("\(n): \(x)")
}
// Prints "0: foo"
// Prints "1: bar"
```

## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Wrappers for Algorithms

- [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference)
- [DropFirstSequence](https://docs.swift.org/latest/documentation/swift/dropfirstsequence)
- [DropWhileSequence](https://docs.swift.org/latest/documentation/swift/dropwhilesequence)
- [FlattenCollection](https://docs.swift.org/latest/documentation/swift/flattencollection)
- [FlattenSequence](https://docs.swift.org/latest/documentation/swift/flattensequence)
- [JoinedSequence](https://docs.swift.org/latest/documentation/swift/joinedsequence)
- [PrefixSequence](https://docs.swift.org/latest/documentation/swift/prefixsequence)
- [Repeated](https://docs.swift.org/latest/documentation/swift/repeated)
- [ReversedCollection](https://docs.swift.org/latest/documentation/swift/reversedcollection)
- [StrideTo](https://docs.swift.org/latest/documentation/swift/strideto)
- [StrideThrough](https://docs.swift.org/latest/documentation/swift/stridethrough)
- [UnfoldSequence](https://docs.swift.org/latest/documentation/swift/unfoldsequence)
- [Zip2Sequence](https://docs.swift.org/latest/documentation/swift/zip2sequence)