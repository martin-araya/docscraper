
# withContiguousStorageIfAvailable(\_:)

Inherited from `Sequence.withContiguousStorageIfAvailable(_:)`.
```swift
func withContiguousStorageIfAvailable<R, E>(_ body: (UnsafeBufferPointer<Element>) throws(E) -> R) throws(E) -> R? where E : Error, R : ~Copyable
```