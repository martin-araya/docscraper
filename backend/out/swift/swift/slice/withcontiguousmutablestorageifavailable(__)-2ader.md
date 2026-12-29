
# withContiguousMutableStorageIfAvailable(\_:)

```swift
func withContiguousMutableStorageIfAvailable<R, Element>(_ body: (_ buffer: inout UnsafeMutableBufferPointer<Element>) throws -> R) rethrows -> R? where Base == UnsafeMutableBufferPointer<Element>
```