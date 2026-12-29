
# EnumeratedSequence.Iterator

The iterator for `EnumeratedSequence`.
```swift
@frozen struct Iterator
```

## Overview

An instance of this iterator wraps a base iterator and yields successive `Int` values, starting at zero, along with the elements of the underlying base iterator. The following example enumerates the elements of an array:
```swift
var iterator = ["foo", "bar"].enumerated().makeIterator()
iterator.next() // (0, "foo")
iterator.next() // (1, "bar")
iterator.next() // nil
```

To create an instance, call `enumerated().makeIterator()` on a sequence or collection.
## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [IteratorProtocol](https://docs.swift.org/latest/documentation/swift/iteratorprotocol) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)