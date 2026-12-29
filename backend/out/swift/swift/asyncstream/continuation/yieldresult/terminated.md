
# AsyncStream.Continuation.YieldResult.terminated

The stream didn’t enqueue the element because the stream was in a terminal state.
```swift
case terminated
```

## Discussion

This indicates the stream terminated prior to calling `yield`, either because the stream finished normally or through cancellation.
## Yield Results

- [AsyncStream.Continuation.YieldResult.enqueued(remaining:)](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/yieldresult/enqueued(remaining:))
- [AsyncStream.Continuation.YieldResult.dropped(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/yieldresult/dropped(_:))