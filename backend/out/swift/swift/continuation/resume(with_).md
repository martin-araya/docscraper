
# resume(with:)

Resume the task awaiting the continuation by having it either return or throw an error based on the state of the given `Result` value
```swift
consuming func resume(with result: sending consuming Result<Success, Failure>)
```

## Parameters

A value to either return or throw from the continuation