
# withTemporaryAllocation(of:capacity:\_:)

Provides scoped access to an output span of the specified type and capacity.
```swift
func withTemporaryAllocation<T, R, E>(of type: T.Type, capacity: Int, _ body: (inout OutputSpan<T>) throws(E) -> R) throws(E) -> R where E : Error, T : ~Copyable, R : ~Copyable
```

## Parameters

The type of the elements in the buffer being temporarily allocated.
The capacity of the output span being temporarily allocated.
A closure to invoke and to which the allocated output span should be passed.
## Return Value

Whatever is returned by `body`.
## Discussion

This function is useful for cheaply allocating storage for a sequence of values for a brief duration. Storage may be allocated on the heap or on the stack, depending on the required size and alignment.
When `body` is called, it is passed an empty `OutputSpan`. `body` may append or initialize elements in the output span. Any elements that have been initialized when `body` returns are deinitialized automatically, and deallocation is also automatic.
Whatever is thrown by `body`.
## Memory Access

- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-9fjn6)
- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-35wrn)
- [withUnsafeMutablePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablepointer(to:_:))
- [withUnsafeBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafebytes(of:_:)-3ywhh)
- [withUnsafeMutableBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablebytes(of:_:))
- [withTemporaryAllocation(byteCount:alignment:\_:)](https://docs.swift.org/latest/documentation/swift/withtemporaryallocation(bytecount:alignment:_:))
- [withUnsafeTemporaryAllocation(of:capacity:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(of:capacity:_:))
- [withUnsafeTemporaryAllocation(byteCount:alignment:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(bytecount:alignment:_:))
- [swap(\_:\_:)](https://docs.swift.org/latest/documentation/swift/swap(_:_:))
- [exchange(\_:with:)](https://docs.swift.org/latest/documentation/swift/exchange(_:with:))