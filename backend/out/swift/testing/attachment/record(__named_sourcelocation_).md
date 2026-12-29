
# record(\_:named:sourceLocation:)

Attach a value to the current test.
```swift
static func record(_ attachableValue: consuming AttachableValue, named preferredName: String? = nil, sourceLocation: SourceLocation = #_sourceLocation)
```

## Parameters

The value to attach.
The preferred name of the attachment to use when saving it. If `nil`, the testing library attempts to generate a reasonable filename for the attached value.
The source location of the call to this function.
## Discussion

When `attachableValue` is an instance of a type that does not conform to the [Sendable](https://developer.apple.com/documentation/swift/sendable) protocol, the testing library calls its [withUnsafeBytes(for:\_:)](https://docs.swift.org/latest/documentation/testing/attachable/withunsafebytes(for:_:)) immediately and records a copy of the resulting buffer instead. If `attachableValue` throws an error when the testing library calls its [withUnsafeBytes(for:\_:)](https://docs.swift.org/latest/documentation/testing/attachable/withunsafebytes(for:_:)) function, the testing library records that error as an issue in the current test.
This function creates a new instance of [Attachment](https://docs.swift.org/latest/documentation/testing/attachment) and immediately attaches it to the current test.