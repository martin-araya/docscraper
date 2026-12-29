
# AsyncThrowingStream.Continuation.Termination.finished(\_:)

The stream finished as a result of calling the continuation’s `finish` method.
```swift
case finished(Failure?)
```

## Discussion

The associated `Failure` value provides the error that terminated the stream. If no error occurred, this value is `nil`.
## Termination States

- [AsyncThrowingStream.Continuation.Termination.cancelled](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/termination/cancelled)