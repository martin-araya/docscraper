
# AsyncStream.Continuation.YieldResult.dropped(\_:)

The stream didn’t enqueue the element because the buffer was full.
```swift
case dropped(Element)
```

## Discussion

The associated element for this case is the element dropped by the stream.
## Yield Results

- [AsyncStream.Continuation.YieldResult.enqueued(remaining:)](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/yieldresult/enqueued(remaining:))
- [AsyncStream.Continuation.YieldResult.terminated](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/yieldresult/terminated)