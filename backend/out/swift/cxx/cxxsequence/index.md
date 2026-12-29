
# CxxSequence

Use this protocol to conform custom C++ sequence types to Swift’s `Sequence` protocol like this:
```swift
protocol CxxSequence<Element> : CxxConvertibleToCollection, Sequence
```

## Overview

```swift
extension MyCxxSequenceType : CxxSequence {}
```

This requires the C++ sequence type to define const methods `begin()` and `end()` which return input iterators into the C++ sequence. The iterator types must conform to `UnsafeCxxInputIterator`.
## Inherits From

[CxxConvertibleToCollection](https://docs.swift.org/latest/documentation/cxx/cxxconvertibletocollection) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Inherited By

[CxxMutableRandomAccessCollection](https://docs.swift.org/latest/documentation/cxx/cxxmutablerandomaccesscollection) · [CxxRandomAccessCollection](https://docs.swift.org/latest/documentation/cxx/cxxrandomaccesscollection)
## Sequences

- [CxxIterator](https://docs.swift.org/latest/documentation/cxx/cxxiterator)
- [CxxSpan](https://docs.swift.org/latest/documentation/cxx/cxxspan)
- [CxxMutableSpan](https://docs.swift.org/latest/documentation/cxx/cxxmutablespan)
- [UnsafeCxxContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxcontiguousiterator)
- [UnsafeCxxInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxinputiterator)
- [UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator)
- [UnsafeCxxMutableInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutableinputiterator)
- [UnsafeCxxMutableRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablerandomaccessiterator)
- [UnsafeCxxRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxrandomaccessiterator)