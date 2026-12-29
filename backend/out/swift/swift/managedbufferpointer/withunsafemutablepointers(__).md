
# withUnsafeMutablePointers(\_:)

Call `body` with `UnsafeMutablePointer`s to the stored `Header` and raw `Element` storage.
```swift
func withUnsafeMutablePointers<E, R>(_ body: (UnsafeMutablePointer<Header>, UnsafeMutablePointer<Element>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

These pointers are valid only for the duration of the call to `body`. The caller is responsible for ensuring that the buffer is not being accessed elsewhere while performing this call.
## Accessing Buffer Contents

- [withUnsafeMutablePointerToElements(\_:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/withunsafemutablepointertoelements(_:))
- [withUnsafeMutablePointerToHeader(\_:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/withunsafemutablepointertoheader(_:))