
# resume(throwing:)

Resume the task that’s awaiting the continuation by throwing the given error.
```swift
func resume(throwing error: consuming E)
```

## Parameters

The error to throw from the continuation.
## Discussion

A continuation must be resumed exactly once. If the continuation has already resumed, then calling this method results in undefined behavior.
After calling this method, control immediately returns to the caller. The task continues executing when its executor schedules it.