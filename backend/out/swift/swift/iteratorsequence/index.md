
# IteratorSequence

A sequence built around an iterator of type `Base`.
```swift
@frozen struct IteratorSequence<Base> where Base : IteratorProtocol
```

## Overview

Useful mostly to recover the ability to use `for`…`in`, given just an iterator `i`:
```swift
for x in IteratorSequence(i) { ... }
```

## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [IteratorProtocol](https://docs.swift.org/latest/documentation/swift/iteratorprotocol) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Indices and Iterators

- [IndexingIterator](https://docs.swift.org/latest/documentation/swift/indexingiterator)
- [EnumeratedIterator](https://docs.swift.org/latest/documentation/swift/enumeratediterator)
- [SetIterator](https://docs.swift.org/latest/documentation/swift/setiterator)
- [StrideThroughIterator](https://docs.swift.org/latest/documentation/swift/stridethroughiterator)
- [StrideToIterator](https://docs.swift.org/latest/documentation/swift/stridetoiterator)