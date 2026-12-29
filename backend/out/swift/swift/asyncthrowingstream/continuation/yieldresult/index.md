
# AsyncThrowingStream.Continuation.YieldResult

A type that indicates the result of yielding a value to a client, by way of the continuation.
```swift
enum YieldResult
```

## Overview

The various `yield` methods of `AsyncThrowingStream.Continuation` return this type to indicate the success or failure of yielding an element to the continuation.
## Conforms To

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Producing Elements

- [yield(\_:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yield(_:))
- [yield(with:)](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yield(with:))
- [yield()](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation/yield())