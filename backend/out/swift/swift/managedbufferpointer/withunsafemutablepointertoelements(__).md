
# withUnsafeMutablePointerToElements(\_:)

Call `body` with an `UnsafeMutablePointer` to the `Element` storage.
```swift
func withUnsafeMutablePointerToElements<E, R>(_ body: (UnsafeMutablePointer<Element>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

This pointer is valid only for the duration of the call to `body`. The caller is responsible for ensuring that the buffer is not being accessed anyone else while performing this call.
## Accessing Buffer Contents

- [withUnsafeMutablePointerToHeader(\_:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/withunsafemutablepointertoheader(_:))
- [withUnsafeMutablePointers(\_:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/withunsafemutablepointers(_:))