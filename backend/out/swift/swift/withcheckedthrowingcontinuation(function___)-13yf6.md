
# withCheckedThrowingContinuation(function:\_:)

```swift
@abi(nonisolated(nonsending) func withCheckedThrowingContinuationNonisolatedNonsending<T>(function: String, _ body: (CheckedContinuation<T, Error>) -> Void) async throws(Error) -> sending T) nonisolated(nonsending) func withCheckedThrowingContinuation<T>(function: String = #function, _ body: (CheckedContinuation<T, Error>) -> Void) async throws(Error) -> sending T
```

## Continuations

- [Continuation](https://docs.swift.org/latest/documentation/swift/continuation)
- [withContinuation(of:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:_:))
- [withContinuation(of:throwing:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:throwing:_:))
- [CheckedContinuation](https://docs.swift.org/latest/documentation/swift/checkedcontinuation)
- [withCheckedContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(function:_:))
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-2k46m)
- [UnsafeContinuation](https://docs.swift.org/latest/documentation/swift/unsafecontinuation)
- [withUnsafeContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(_:))
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-32nwt)
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-7zhvy)