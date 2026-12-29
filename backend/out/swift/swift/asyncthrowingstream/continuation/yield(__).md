
# yield(\_:)

Resume the task awaiting the next iteration point by having it return normally from its suspension point with a given element.
```swift
@discardableResult func yield(_ value: sending Element) -> YieldResult
```

## Parameters

The value to yield from the continuation.
## Return Value

A `YieldResult` that indicates the success or failure of the yield operation.
## Discussion

If nothing is awaiting the next value, the method attempts to buffer the result’s element.
This can be called more than once and returns to the caller immediately without blocking for any awaiting consumption from the iteration.
## Producing Elements

- [yield(with:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yield(with:))
- [yield()](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yield())
- [AsyncThrowingStream.Continuation.YieldResult](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yieldresult)