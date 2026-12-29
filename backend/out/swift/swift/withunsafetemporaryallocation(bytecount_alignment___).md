
# withUnsafeTemporaryAllocation(byteCount:alignment:\_:)

Provides scoped access to a raw buffer pointer with the specified byte count and alignment.
```swift
func withUnsafeTemporaryAllocation<R, E>(byteCount: Int, alignment: Int, _ body: (UnsafeMutableRawBufferPointer) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Parameters

The number of bytes to temporarily allocate. `byteCount` must not be negative.
The alignment of the new, temporary region of allocated memory, in bytes. `alignment` must be a whole power of 2.
A closure to invoke and to which the allocated buffer pointer should be passed.
## Return Value

Whatever is returned by `body`.
## Discussion

Whatever is thrown by `body`.
This function is useful for cheaply allocating raw storage for a brief duration. Storage may be allocated on the heap or on the stack, depending on the required size and alignment.
When `body` is called, the contents of the buffer pointer passed to it are in an unspecified, uninitialized state. `body` is responsible for initializing the buffer pointer before it is used *and* for deinitializing it before returning, but deallocation is automatic.
The buffer pointer passed to `body` (as well as any pointers to elements in the buffer) must not escape. It will be deallocated when `body` returns and cannot be used afterward.
## Memory Access

- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-9fjn6)
- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-35wrn)
- [withUnsafeMutablePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablepointer(to:_:))
- [withUnsafeBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafebytes(of:_:)-3ywhh)
- [withUnsafeMutableBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablebytes(of:_:))
- [withTemporaryAllocation(byteCount:alignment:\_:)](https://docs.swift.org/latest/documentation/swift/withtemporaryallocation(bytecount:alignment:_:))
- [withTemporaryAllocation(of:capacity:\_:)](https://docs.swift.org/latest/documentation/swift/withtemporaryallocation(of:capacity:_:))
- [withUnsafeTemporaryAllocation(of:capacity:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(of:capacity:_:))
- [swap(\_:\_:)](https://docs.swift.org/latest/documentation/swift/swap(_:_:))
- [exchange(\_:with:)](https://docs.swift.org/latest/documentation/swift/exchange(_:with:))