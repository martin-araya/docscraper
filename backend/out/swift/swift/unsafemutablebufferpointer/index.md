
# UnsafeMutableBufferPointer

A nonowning collection interface to a buffer of mutable elements stored contiguously in memory.
```swift
@frozen struct UnsafeMutableBufferPointer<Element> where Element : ~Copyable
```

## Overview

You can use an `UnsafeMutableBufferPointer` instance in low level operations to eliminate uniqueness checks and, in release mode, bounds checks. Bounds checks are always performed in debug mode.
## UnsafeMutableBufferPointer Semantics

An `UnsafeMutableBufferPointer` instance is a view into memory and does not own the memory that it references. Copying a value of type `UnsafeMutableBufferPointer` does not copy the instances stored in the underlying memory. However, initializing another collection with an `UnsafeMutableBufferPointer` instance copies the instances out of the referenced memory and into the new collection.
## Conforms To

[AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable) · [BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [MutableCollection](https://docs.swift.org/latest/documentation/swift/mutablecollection) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence)
## Typed Pointers

- [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer)
- [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer)
- [UnsafeBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafebufferpointer)