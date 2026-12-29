
# stride

The number of bytes from the start of one instance of `T` to the start of the next when stored in contiguous memory or in an `Array<T>`.
```swift
static var stride: Int { get }
```

## Discussion

This is the same as the number of bytes moved when an `UnsafePointer<T>` instance is incremented. `T` may have a lower minimal alignment that trades runtime performance for space efficiency. This value is always positive.
## Accessing the Layout of a Type

- [size](https://docs.swift.org/latest/documentation/swift/memorylayout/size)
- [alignment](https://docs.swift.org/latest/documentation/swift/memorylayout/alignment)