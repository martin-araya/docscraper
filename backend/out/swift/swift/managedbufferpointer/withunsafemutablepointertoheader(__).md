
# withUnsafeMutablePointerToHeader(\_:)

Call `body` with an `UnsafeMutablePointer` to the stored `Header`.
```swift
func withUnsafeMutablePointerToHeader<E, R>(_ body: (UnsafeMutablePointer<Header>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

This pointer is valid only for the duration of the call to `body`. The caller is responsible for ensuring that the buffer is not being accessed anyone else while performing this call.
## Accessing Buffer Contents

- [withUnsafeMutablePointerToElements(\_:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/withunsafemutablepointertoelements(_:))
- [withUnsafeMutablePointers(\_:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/withunsafemutablepointers(_:))