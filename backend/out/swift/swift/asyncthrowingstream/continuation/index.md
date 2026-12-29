
# AsyncThrowingStream.Continuation

A mechanism to interface between synchronous code and an asynchronous stream.
```swift
struct Continuation
```

## Overview

The closure you provide to the `AsyncThrowingStream` in `init(_:bufferingPolicy:_:)` receives an instance of this type when invoked. Use this continuation to provide elements to the stream by calling one of the `yield` methods, then terminate the stream normally by calling the `finish()` method. You can also use the continuation’s `finish(throwing:)` method to terminate the stream by throwing an error.
Unlike other continuations in Swift, `AsyncThrowingStream.Continuation` supports escaping.
## Conforms To

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Creating a Continuation-Based Stream

- [init(\_:bufferingPolicy:\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/init(_:bufferingpolicy:_:))
- [AsyncThrowingStream.Continuation.BufferingPolicy](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/bufferingpolicy)