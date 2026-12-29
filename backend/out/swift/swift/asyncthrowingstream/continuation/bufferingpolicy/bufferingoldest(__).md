
# AsyncThrowingStream.Continuation.BufferingPolicy.bufferingOldest(\_:)

When the buffer is full, discard the newly received element.
```swift
case bufferingOldest(Int)
```

## Discussion

This strategy enforces keeping at most the specified number of oldest values.
If the specified number is zero or negative, no elements are buffered. In that case, an iterator receives an element only if it is already awaiting a value when the continuation yields.
## Buffering Policies

- [AsyncThrowingStream.Continuation.BufferingPolicy.unbounded](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/bufferingpolicy/unbounded)
- [AsyncThrowingStream.Continuation.BufferingPolicy.bufferingNewest(\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/bufferingpolicy/bufferingnewest(_:))