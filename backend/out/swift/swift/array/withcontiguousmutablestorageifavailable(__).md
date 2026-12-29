
# withContiguousMutableStorageIfAvailable(\_:)

Inherited from `MutableCollection.withContiguousMutableStorageIfAvailable(_:)`.
```swift
mutating func withContiguousMutableStorageIfAvailable<R>(_ body: (inout UnsafeMutableBufferPointer<Element>) throws -> R) rethrows -> R?
```

## Accessing Underlying Storage

- [withUnsafeBufferPointer(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafebufferpointer(_:))
- [withUnsafeMutableBufferPointer(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafemutablebufferpointer(_:))
- [withUnsafeBytes(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafebytes(_:))
- [withUnsafeMutableBytes(\_:)](https://docs.swift.org/latest/documentation/swift/array/withunsafemutablebytes(_:))
- [withContiguousStorageIfAvailable(\_:)](https://docs.swift.org/latest/documentation/swift/array/withcontiguousstorageifavailable(_:))