
# record(\_:sourceLocation:)

Attach an attachment to the current test.
```swift
static func record(_ attachment: consuming `Self`, sourceLocation: SourceLocation = #_sourceLocation)
```

## Parameters

The attachment to attach.
The source location of the call to this function.
## Discussion

When `attachableValue` is an instance of a type that does not conform to the [Sendable](https://developer.apple.com/documentation/swift/sendable) protocol, the testing library calls its [withUnsafeBytes(for:\_:)](https://docs.swift.org/latest/documentation/testing/attachable/withunsafebytes(for:_:)) immediately and records a copy of the resulting buffer instead. If `attachableValue` throws an error when the testing library calls its [withUnsafeBytes(for:\_:)](https://docs.swift.org/latest/documentation/testing/attachable/withunsafebytes(for:_:)) function, the testing library records that error as an issue in the current test.