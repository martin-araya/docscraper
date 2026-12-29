
# baseAddress

A pointer to the first byte of the buffer.
```swift
var baseAddress: UnsafeMutableRawPointer? { get }
```

## Discussion

If the `baseAddress` of this buffer is `nil`, the count is zero. However, a buffer can have a `count` of zero even with a non-`nil` base address.