
# UnsafeCxxContiguousIterator

Bridged C++ iterator that allows traversing elements of a random access collection that are stored in contiguous memory segments.
```swift
protocol UnsafeCxxContiguousIterator : UnsafeCxxRandomAccessIterator
```

## Overview

Mostly useful for optimizing operations with containers that conform to `CxxRandomAccessCollection` and should not generally be used directly.
https://en.cppreference.com/w/cpp/named\_req/ContiguousIterator
## Inherits From

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [UnsafeCxxInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxinputiterator) · [UnsafeCxxRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxrandomaccessiterator)
## Inherited By

[UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator)
## Sequences

- [CxxSequence](https://docs.swift.org/latest/documentation/cxx/cxxsequence)
- [CxxIterator](https://docs.swift.org/latest/documentation/cxx/cxxiterator)
- [CxxSpan](https://docs.swift.org/latest/documentation/cxx/cxxspan)
- [CxxMutableSpan](https://docs.swift.org/latest/documentation/cxx/cxxmutablespan)
- [UnsafeCxxInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxinputiterator)
- [UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator)
- [UnsafeCxxMutableInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutableinputiterator)
- [UnsafeCxxMutableRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablerandomaccessiterator)
- [UnsafeCxxRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxrandomaccessiterator)