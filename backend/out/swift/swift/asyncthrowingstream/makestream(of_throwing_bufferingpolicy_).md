
# makeStream(of:throwing:bufferingPolicy:)

Initializes a new [AsyncThrowingStream](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream) and an [AsyncThrowingStream.Continuation](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation).
```swift
@backDeployed(before: macOS 14.0, iOS 17.0, watchOS 10.0, tvOS 17.0)
static func makeStream(of elementType: Element.Type = Element.self, throwing failureType: Failure.Type = Failure.self, bufferingPolicy limit: Continuation.BufferingPolicy = .unbounded) -> (stream: AsyncThrowingStream<Element, Failure>, continuation: AsyncThrowingStream<Element, Failure>.Continuation) where Failure == any Error
```

## Parameters

The element type of the stream.
The failure type of the stream.
The buffering policy that the stream should use.
## Return Value

A tuple containing the stream and its continuation. The continuation should be passed to the producer while the stream should be passed to the consumer.