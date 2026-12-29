
# exchange(\_:with:)

Replaces the value of a mutable value with the supplied new value, returning the original.
```swift
func exchange<T>(_ item: inout T, with newValue: consuming T) -> T where T : ~Copyable
```

## Parameters

A mutable binding.
The new value of `item`.
## Return Value

The original value of `item`.
## Memory Access

- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-9fjn6)
- [withUnsafePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafepointer(to:_:)-35wrn)
- [withUnsafeMutablePointer(to:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablepointer(to:_:))
- [withUnsafeBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafebytes(of:_:)-3ywhh)
- [withUnsafeMutableBytes(of:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafemutablebytes(of:_:))
- [withTemporaryAllocation(byteCount:alignment:\_:)](https://docs.swift.org/latest/documentation/swift/withtemporaryallocation(bytecount:alignment:_:))
- [withTemporaryAllocation(of:capacity:\_:)](https://docs.swift.org/latest/documentation/swift/withtemporaryallocation(of:capacity:_:))
- [withUnsafeTemporaryAllocation(of:capacity:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(of:capacity:_:))
- [withUnsafeTemporaryAllocation(byteCount:alignment:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafetemporaryallocation(bytecount:alignment:_:))
- [swap(\_:\_:)](https://docs.swift.org/latest/documentation/swift/swap(_:_:))