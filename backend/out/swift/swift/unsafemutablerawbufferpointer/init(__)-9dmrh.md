
# init(\_:)

Creates a raw buffer over the contiguous bytes in the given typed buffer.
```swift
init<T>(_ buffer: UnsafeMutableBufferPointer<T>) where T : ~Copyable
```

## Parameters

The typed buffer to convert to a raw buffer. The buffer’s type `T` must be a trivial type.