
# withTemporaryAllocation(byteCount:alignment:\_:)

Provides scoped access to an output raw span with the specified byte count and alignment.
```swift
func withTemporaryAllocation<R, E>(byteCount: Int, alignment: Int, _ body: (inout OutputRawSpan) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Parameters

The number of bytes to temporarily allocate. `byteCount` must not be negative.
The alignment of the new, temporary region of allocated memory, in bytes. `alignment` must be a whole power of 2.
A closure to invoke and to which the allocated output raw span should be passed.
## Return Value

Whatever is returned by `body`.
## Discussion

This function is useful for cheaply allocating raw storage for a brief duration. Storage may be allocated on the heap or on the stack, depending on the required size and alignment.
When `body` is called, it is passed an empty `OutputRawSpan`. `body` may append bytes to the output raw span. After `body` returns, deallocation is automatic.
Whatever is thrown by `body`.
## Memory Access

- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-9fjn6)
- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-35wrn)
- [withUnsafeMutablePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablepointer(to:_:))
- [withUnsafeBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafebytes(of:_:)-3ywhh)
- [withUnsafeMutableBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablebytes(of:_:))
- [withTemporaryAllocation(of:capacity:\_:)](https://docs.swift.org/latest/documentation/swift/withtemporaryallocation(of:capacity:_:))
- [withUnsafeTemporaryAllocation(of:capacity:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(of:capacity:_:))
- [withUnsafeTemporaryAllocation(byteCount:alignment:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(bytecount:alignment:_:))
- [swap(\_:\_:)](https://docs.swift.org/latest/documentation/swift/swap(_:_:))
- [exchange(\_:with:)](https://docs.swift.org/latest/documentation/swift/exchange(_:with:))