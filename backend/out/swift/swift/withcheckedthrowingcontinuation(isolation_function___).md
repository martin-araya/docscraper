
# withCheckedThrowingContinuation(isolation:function:\_:)

Source-compatibility overload; replaced by [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-2k46m).
```swift
@backDeployed(before: macOS 15.0, iOS 18.0, watchOS 11.0, tvOS 18.0, visionOS 2.0)
func withCheckedThrowingContinuation<T>(isolation: isolated (any Actor)?, function: String = #function, _ body: (CheckedContinuation<T, Error>) -> Void) async throws -> sending T
```

## Deprecated

- [extractIsolation(\_:)](https://docs.swift.org/latest/documentation/swift/extractisolation(_:))
- [withCheckedContinuation(isolation:function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(isolation:function:_:))
- [withUnsafeContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(isolation:_:))
- [AnyActor](https://docs.swift.org/latest/documentation/swift/anyactor)
- [ConcurrentValue](https://docs.swift.org/latest/documentation/swift/concurrentvalue)
- [Job](https://docs.swift.org/latest/documentation/swift/job)
- [PartialAsyncTask](https://docs.swift.org/latest/documentation/swift/partialasynctask)
- [UnsafeConcurrentValue](https://docs.swift.org/latest/documentation/swift/unsafeconcurrentvalue)
- [UnsafeSendable](https://docs.swift.org/latest/documentation/swift/unsafesendable)
- [UnsafeThrowingContinuation](https://docs.swift.org/latest/documentation/swift/unsafethrowingcontinuation)
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))