
# endIndex

The “past the end” position—that is, the position one greater than the last valid subscript argument.
```swift
var endIndex: Int { get }
```

## Discussion

The `endIndex` property of an `UnsafeMutableBufferPointer` instance is always identical to `count`.