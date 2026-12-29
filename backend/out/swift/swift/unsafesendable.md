
# UnsafeSendable

A type whose values can safely be passed across concurrency domains by copying, but which disables some safety checking at the conformance site.
```swift
protocol UnsafeSendable : Sendable
```

## Overview

Use an unchecked conformance to `Sendable` instead — for example:
```swift
struct MyStructure: @unchecked Sendable { ... }
```

## Inherits From

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Deprecated

- [extractIsolation(\_:)](https://docs.swift.org/latest/documentation/swift/extractisolation(_:))
- [withCheckedContinuation(isolation:function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(isolation:function:_:))
- [withCheckedThrowingContinuation(isolation:function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(isolation:function:_:))
- [withUnsafeContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(isolation:_:))
- [AnyActor](https://docs.swift.org/latest/documentation/swift/anyactor)
- [ConcurrentValue](https://docs.swift.org/latest/documentation/swift/concurrentvalue)
- [Job](https://docs.swift.org/latest/documentation/swift/job)
- [PartialAsyncTask](https://docs.swift.org/latest/documentation/swift/partialasynctask)
- [UnsafeConcurrentValue](https://docs.swift.org/latest/documentation/swift/unsafeconcurrentvalue)
- [UnsafeThrowingContinuation](https://docs.swift.org/latest/documentation/swift/unsafethrowingcontinuation)
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))