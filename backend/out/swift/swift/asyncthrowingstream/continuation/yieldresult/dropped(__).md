
# AsyncThrowingStream.Continuation.YieldResult.dropped(\_:)

The stream didn’t enqueue the element because the buffer was full.
```swift
case dropped(Element)
```

## Discussion

The associated element for this case is the element that the stream dropped.
## Yield Results

- [AsyncThrowingStream.Continuation.YieldResult.enqueued(remaining:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yieldresult/enqueued(remaining:))
- [AsyncThrowingStream.Continuation.YieldResult.terminated](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yieldresult/terminated)