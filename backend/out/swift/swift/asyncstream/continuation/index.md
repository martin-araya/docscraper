
# AsyncStream.Continuation

A mechanism to interface between synchronous code and an asynchronous stream.
```swift
struct Continuation
```

## Overview

The closure you provide to the `AsyncStream` in `init(_:bufferingPolicy:_:)` receives an instance of this type when invoked. Use this continuation to provide elements to the stream by calling one of the `yield` methods, then terminate the stream normally by calling the `finish()` method.
Unlike other continuations in Swift, `AsyncStream.Continuation` supports escaping.
## Conforms To

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Creating a Continuation-Based Stream

- [init(\_:bufferingPolicy:\_:)](https://docs.swift.org/latest/documentation/swift/asyncstream/init(_:bufferingpolicy:_:))
- [AsyncStream.Continuation.BufferingPolicy](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/bufferingpolicy)