
# withContiguousStorageIfAvailable(\_:)

Inherited from `Sequence.withContiguousStorageIfAvailable(_:)`.
```swift
func withContiguousStorageIfAvailable<R>(_ body: (UnsafeBufferPointer<Element>) throws -> R) rethrows -> R?
```

## Accessing Underlying Storage

- [withUnsafeBufferPointer(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafebufferpointer(_:))
- [withUnsafeMutableBufferPointer(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafemutablebufferpointer(_:))
- [withUnsafeBytes(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafebytes(_:))
- [withUnsafeMutableBytes(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafemutablebytes(_:))
- [withContiguousMutableStorageIfAvailable(\_:)](https://docs.swift.org/latest/documentation/swift/array/withcontiguousmutablestorageifavailable(_:))