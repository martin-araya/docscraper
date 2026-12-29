
# withUnsafeContinuation(isolation:\_:)

Source-compatibility overload; replaced by [withUnsafeContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(_:)).
```swift
func withUnsafeContinuation<T>(isolation: isolated (any Actor)?, _ fn: (UnsafeContinuation<T, Never>) -> Void) async -> sending T
```

## Deprecated

- [extractIsolation(\_:)](https://docs.swift.org/latest/documentation/swift/extractisolation(_:))
- [withCheckedContinuation(isolation:function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(isolation:function:_:))
- [withCheckedThrowingContinuation(isolation:function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(isolation:function:_:))
- [AnyActor](https://docs.swift.org/latest/documentation/swift/anyactor)
- [ConcurrentValue](https://docs.swift.org/latest/documentation/swift/concurrentvalue)
- [Job](https://docs.swift.org/latest/documentation/swift/job)
- [PartialAsyncTask](https://docs.swift.org/latest/documentation/swift/partialasynctask)
- [UnsafeConcurrentValue](https://docs.swift.org/latest/documentation/swift/unsafeconcurrentvalue)
- [UnsafeSendable](https://docs.swift.org/latest/documentation/swift/unsafesendable)
- [UnsafeThrowingContinuation](https://docs.swift.org/latest/documentation/swift/unsafethrowingcontinuation)
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))