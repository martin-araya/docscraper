
# AsyncStream.Continuation.BufferingPolicy.bufferingNewest(\_:)

When the buffer is full, discard the oldest element in the buffer.
```swift
case bufferingNewest(Int)
```

## Discussion

This strategy enforces keeping at most the specified number of newest values.
If the specified number is zero or negative, no elements are buffered. In that case, an iterator receives an element only if it is already awaiting a value when the continuation yields.
## Buffering Policies

- [AsyncStream.Continuation.BufferingPolicy.unbounded](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/bufferingpolicy/unbounded)
- [AsyncStream.Continuation.BufferingPolicy.bufferingOldest(\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/bufferingpolicy/bufferingoldest(_:))