
# makeStream(of:bufferingPolicy:)

Initializes a new [AsyncStream](https://docs.swift.org/latest/documentation/swift/asyncstream) and an [AsyncStream.Continuation](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation).
```swift
@backDeployed(before: macOS 14.0, iOS 17.0, watchOS 10.0, tvOS 17.0)
static func makeStream(of elementType: Element.Type = Element.self, bufferingPolicy limit: Continuation.BufferingPolicy = .unbounded) -> (stream: AsyncStream<Element>, continuation: AsyncStream<Element>.Continuation)
```

## Parameters

The element type of the stream.
The buffering policy that the stream should use.
## Return Value

A tuple containing the stream and its continuation. The continuation should be passed to the producer while the stream should be passed to the consumer.