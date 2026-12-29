
# deinitialize()

Deinitializes every instance in this buffer slice.
```swift
@discardableResult func deinitialize<Element>() -> UnsafeMutableRawBufferPointer where Base == UnsafeMutableBufferPointer<Element>
```

## Return Value

A raw buffer to the same range of memory as this buffer. The range of memory is still bound to `Element`.
## Discussion

The region of memory underlying this buffer slice must be fully initialized. After calling `deinitialize(count:)`, the memory is uninitialized, but still bound to the `Element` type.
All buffer elements must already be initialized.