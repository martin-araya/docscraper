
# baseAddress

A pointer to the first element of the buffer.
```swift
var baseAddress: UnsafeMutablePointer<Element>? { get }
```

## Discussion

If the `baseAddress` of this buffer is `nil`, the count is zero. However, a buffer can have a `count` of zero even with a non-`nil` base address.