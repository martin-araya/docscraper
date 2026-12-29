
# subscript(\_:)

Accesses the capture with the specified name, if a capture with that name exists.
```swift
subscript(name: String) -> AnyRegexOutput.Element? { get }
```

## Parameters

The name of the capture to access.
## Return Value

An element providing information about the capture, if there is a capture named `name`; otherwise, `nil`.