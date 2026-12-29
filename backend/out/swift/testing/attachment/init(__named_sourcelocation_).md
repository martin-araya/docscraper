
# init(\_:named:sourceLocation:)

Initialize an instance of this type that encloses the given attachable value.
```swift
init(_ attachableValue: consuming AttachableValue, named preferredName: String? = nil, sourceLocation: SourceLocation = #_sourceLocation)
```

## Parameters

The value that will be attached to the output of the test run.
The preferred name of the attachment to use when saving it. If `nil`, the testing library attempts to generate a reasonable filename for the attached value.
The source location of the call to this initializer. This value is used when recording issues associated with the attachment.