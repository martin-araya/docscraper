
# resume(returning:)

Resume the task awaiting the continuation by having it return from its suspension point
```swift
consuming func resume(returning value: sending consuming Success) where Failure == Never
```

## Parameters

The value to return from the continuation