
# AtomicOptionalRepresentable

An atomic value that also supports atomic operations when wrapped in an `Optional`. Atomic optional representable types come with a standalone atomic representation for their optional-wrapped variants.
```swift
protocol AtomicOptionalRepresentable : AtomicRepresentable
```

## Inherits From

[AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable)
## Conforming Types

[ObjectIdentifier](https://docs.swift.org/latest/documentation/swift/objectidentifier) · [OpaquePointer](https://docs.swift.org/latest/documentation/swift/opaquepointer) · [Unmanaged](https://docs.swift.org/latest/documentation/swift/unmanaged) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafeMutableRawPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawpointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer) · [UnsafeRawPointer](https://docs.swift.org/latest/documentation/swift/unsaferawpointer)
## Atomic Values

- [Atomic](https://docs.swift.org/latest/documentation/synchronization/atomic)
- [AtomicLazyReference](https://docs.swift.org/latest/documentation/synchronization/atomiclazyreference)
- [WordPair](https://docs.swift.org/latest/documentation/synchronization/wordpair)
- [AtomicRepresentable](https://docs.swift.org/latest/documentation/synchronization/atomicrepresentable)