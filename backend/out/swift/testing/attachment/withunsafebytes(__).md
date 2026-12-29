
# withUnsafeBytes(\_:)

Call a function and pass a buffer representing the value of this instance’s [attachableValue](https://docs.swift.org/latest/documentation/testing/attachment/attachablevalue-2tnj5) property to it.
```swift
borrowing func withUnsafeBytes<R>(_ body: (UnsafeRawBufferPointer) throws -> R) throws -> R
```

## Parameters

A function to call. A temporary buffer containing a data representation of this instance is passed to it.
## Return Value

Whatever is returned by `body`.
## Discussion

Whatever is thrown by `body`, or any error that prevented the creation of the buffer.
The testing library uses this function when saving an attachment. This function calls the [withUnsafeBytes(for:\_:)](https://docs.swift.org/latest/documentation/testing/attachable/withunsafebytes(for:_:)) function on this attachment’s [attachableValue](https://docs.swift.org/latest/documentation/testing/attachment/attachablevalue-2tnj5) property.