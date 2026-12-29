
# withUnsafeMutablePointerToHeader(\_:)

Call `body` with an `UnsafeMutablePointer` to the stored `Header`.
```swift
final func withUnsafeMutablePointerToHeader<E, R>(_ body: (UnsafeMutablePointer<Header>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

This pointer is valid only for the duration of the call to `body`. The caller is responsible for ensuring that the buffer is not being accessed elsewhere while performing this call.