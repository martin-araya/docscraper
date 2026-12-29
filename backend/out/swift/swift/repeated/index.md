
# Repeated

A collection whose elements are all identical.
```swift
@frozen struct Repeated<Element>
```

## Overview

You create an instance of the `Repeated` collection by calling the `repeatElement(_:count:)` function. The following example creates a collection containing the name “Humperdinck” repeated five times:
```swift
let repeatedName = repeatElement("Humperdinck", count: 5)
for name in repeatedName {
    print(name)
}
// "Humperdinck"
// "Humperdinck"
// "Humperdinck"
// "Humperdinck"
// "Humperdinck"
```

## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Wrappers for Algorithms

- [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference)
- [DropFirstSequence](https://docs.swift.org/latest/documentation/swift/dropfirstsequence)
- [DropWhileSequence](https://docs.swift.org/latest/documentation/swift/dropwhilesequence)
- [EnumeratedSequence](https://docs.swift.org/latest/documentation/swift/enumeratedsequence)
- [FlattenCollection](https://docs.swift.org/latest/documentation/swift/flattencollection)
- [FlattenSequence](https://docs.swift.org/latest/documentation/swift/flattensequence)
- [JoinedSequence](https://docs.swift.org/latest/documentation/swift/joinedsequence)
- [PrefixSequence](https://docs.swift.org/latest/documentation/swift/prefixsequence)
- [ReversedCollection](https://docs.swift.org/latest/documentation/swift/reversedcollection)
- [StrideTo](https://docs.swift.org/latest/documentation/swift/strideto)
- [StrideThrough](https://docs.swift.org/latest/documentation/swift/stridethrough)
- [UnfoldSequence](https://docs.swift.org/latest/documentation/swift/unfoldsequence)
- [Zip2Sequence](https://docs.swift.org/latest/documentation/swift/zip2sequence)