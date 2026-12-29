
# init(start:count:)

Creates a buffer over the specified number of contiguous bytes starting at the given pointer.
```swift
init(start: UnsafeMutableRawPointer?, count: Int)
```

## Parameters

The address of the memory that starts the buffer. If `starts` is `nil`, `count` must be zero. However, `count` may be zero even for a non-`nil` `start`.
The number of bytes to include in the buffer. `count` must not be negative.