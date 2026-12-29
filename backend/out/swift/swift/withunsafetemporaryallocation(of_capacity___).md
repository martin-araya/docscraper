
# withUnsafeTemporaryAllocation(of:capacity:\_:)

Provides scoped access to a buffer pointer to memory of the specified type and with the specified capacity.
```swift
func withUnsafeTemporaryAllocation<T, R, E>(of type: T.Type, capacity: Int, _ body: (UnsafeMutableBufferPointer<T>) throws(E) -> R) throws(E) -> R where E : Error, T : ~Copyable, R : ~Copyable
```

## Parameters

The type of the elements in the buffer being temporarily allocated.
The capacity of the buffer pointer being temporarily allocated.
A closure to invoke and to which the allocated buffer pointer should be passed.
## Return Value

Whatever is returned by `body`.
## Discussion

Whatever is thrown by `body`.
This function is useful for cheaply allocating storage for a sequence of values for a brief duration. Storage may be allocated on the heap or on the stack, depending on the required size and alignment.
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
- [withUnsafeTemporaryAllocation(byteCount:alignment:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(bytecount:alignment:_:))
- [swap(\_:\_:)](https://docs.swift.org/latest/documentation/swift/swap(_:_:))
- [exchange(\_:with:)](https://docs.swift.org/latest/documentation/swift/exchange(_:with:))