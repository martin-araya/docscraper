
# init(\_:)

Creates a new raw pointer from the given typed pointer.
```swift
init<T>(_ other: UnsafeMutablePointer<T>) where T : ~Copyable
```

## Parameters

The typed pointer to convert.
## Discussion

Use this initializer to explicitly convert `other` to an `UnsafeMutableRawPointer` instance. This initializer creates a new pointer to the same address as `other` and performs no allocation or copying.