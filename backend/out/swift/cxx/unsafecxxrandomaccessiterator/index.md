
# UnsafeCxxRandomAccessIterator

Bridged C++ iterator that allows computing the distance between two of its instances, and advancing an instance by a given number of elements.
```swift
protocol UnsafeCxxRandomAccessIterator : UnsafeCxxInputIterator
```

## Overview

Mostly useful for conforming a type to the `CxxRandomAccessCollection` protocol and should not generally be used directly.
https://en.cppreference.com/w/cpp/named\_req/RandomAccessIterator
## Inherits From

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [UnsafeCxxInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxinputiterator)
## Inherited By

[UnsafeCxxContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxcontiguousiterator) · [UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator) · [UnsafeCxxMutableRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablerandomaccessiterator)
## Conforming Types

[UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer)
## Sequences

- [CxxSequence](https://docs.swift.org/latest/documentation/cxx/cxxsequence)
- [CxxIterator](https://docs.swift.org/latest/documentation/cxx/cxxiterator)
- [CxxSpan](https://docs.swift.org/latest/documentation/cxx/cxxspan)
- [CxxMutableSpan](https://docs.swift.org/latest/documentation/cxx/cxxmutablespan)
- [UnsafeCxxContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxcontiguousiterator)
- [UnsafeCxxInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxinputiterator)
- [UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator)
- [UnsafeCxxMutableInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutableinputiterator)
- [UnsafeCxxMutableRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablerandomaccessiterator)