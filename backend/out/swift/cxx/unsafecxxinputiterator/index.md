
# UnsafeCxxInputIterator

Bridged C++ iterator that allows to traverse the elements of a sequence using a for-in loop.
```swift
protocol UnsafeCxxInputIterator : Equatable
```

## Overview

Mostly useful for conforming a type to the `CxxSequence` protocol. Do not directly use this protocol in Swift.
https://en.cppreference.com/w/cpp/named\_req/InputIterator
## Inherits From

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable)
## Inherited By

[UnsafeCxxContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxcontiguousiterator) · [UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator) · [UnsafeCxxMutableInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutableinputiterator) · [UnsafeCxxMutableRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablerandomaccessiterator) · [UnsafeCxxRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxrandomaccessiterator)
## Conforming Types

[Optional](https://docs.swift.org/latest/documentation/swift/optional) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer)
## Sequences

- [CxxSequence](https://docs.swift.org/latest/documentation/cxx/cxxsequence)
- [CxxIterator](https://docs.swift.org/latest/documentation/cxx/cxxiterator)
- [CxxSpan](https://docs.swift.org/latest/documentation/cxx/cxxspan)
- [CxxMutableSpan](https://docs.swift.org/latest/documentation/cxx/cxxmutablespan)
- [UnsafeCxxContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxcontiguousiterator)
- [UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator)
- [UnsafeCxxMutableInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutableinputiterator)
- [UnsafeCxxMutableRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablerandomaccessiterator)
- [UnsafeCxxRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxrandomaccessiterator)