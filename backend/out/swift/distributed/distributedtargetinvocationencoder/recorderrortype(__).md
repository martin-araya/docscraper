
# recordErrorType(\_:)

Record the error type of the distributed method. This method will not be invoked if the target is not throwing.
```swift
mutating func recordErrorType<E>(_ type: E.Type) throws where E : Error
```

## Parameters

The type of error that was declared to be thrown by the invocation target. Currently this can only ever be `Error.self`.