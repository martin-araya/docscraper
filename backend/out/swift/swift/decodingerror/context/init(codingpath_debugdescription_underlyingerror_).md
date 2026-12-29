
# init(codingPath:debugDescription:underlyingError:)

Creates a new context with the given path of coding keys and a description of what went wrong.
```swift
init(codingPath: [any CodingKey], debugDescription: String, underlyingError: Error? = nil)
```

## Parameters

The path of coding keys taken to get to the point of the failing decode call.
A description of what went wrong, for debugging purposes.
The underlying error which caused this error, if any.