
# init(\_:)

Explicit construction from an UnsafeMutablePointer.
```swift
init?<U>(_ from: UnsafeMutablePointer<U>?)
```

## Discussion

Returns nil if `from` is nil.
This is inherently unsafe; UnsafeMutablePointer assumes the referenced memory has +1 strong ownership semantics, whereas AutoreleasingUnsafeMutablePointer implies +0 semantics.
Accessing `pointee` as a type that is unrelated to the underlying memory’s bound type is undefined.
## Converting Pointers

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/autoreleasingunsafemutablepointer/init(_:)-4mrz1)