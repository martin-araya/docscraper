
# AsyncThrowingStream.Continuation.YieldResult.terminated

The stream didn’t enqueue the element because the stream was in a terminal state.
```swift
case terminated
```

## Discussion

This indicates the stream terminated prior to calling `yield`, either because the stream finished normally or through cancellation, or it threw an error.
## Yield Results

- [AsyncThrowingStream.Continuation.YieldResult.enqueued(remaining:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yieldresult/enqueued(remaining:))
- [AsyncThrowingStream.Continuation.YieldResult.dropped(\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yieldresult/dropped(_:))