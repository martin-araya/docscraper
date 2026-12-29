
# init(\_:)

Converts a typed `UnsafePointer` to an opaque C pointer.
```swift
init<T>(_ from: UnsafePointer<T>) where T : ~Copyable
```