
# swap(\_:\_:)

Exchanges the values of the two arguments.
```swift
func swap<T>(_ a: inout T, _ b: inout T) where T : ~Copyable
```

## Parameters

The first value to swap.
The second value to swap.
## Discussion

The two arguments must not alias each other. To swap two elements of a mutable collection, use the `swapAt(_:_:)` method of that collection instead of this function.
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
- [exchange(\_:with:)](https://docs.swift.org/latest/documentation/swift/exchange(_:with:))