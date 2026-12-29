
# withCheckedThrowingContinuation(function:\_:)

Invokes the passed in closure with a checked continuation for the current task.
```swift
@abi(nonisolated(nonsending) func withCheckedThrowingContinuationNonisolatedNonsending<T, E>(function: String, _ body: (CheckedContinuation<T, E>) -> Void) async throws(E) -> sending T where E : Error) nonisolated(nonsending) func withCheckedThrowingContinuation<T, E>(function: String = #function, _ body: (CheckedContinuation<T, E>) -> Void) async throws(E) -> sending T where E : Error
```

## Parameters

A string identifying the declaration that is the notional source for the continuation, used to identify the continuation in runtime diagnostics related to misuse of this continuation.
A closure that takes a `CheckedContinuation` parameter.
## Return Value

The value continuation is resumed with.
## Discussion

The body of the closure executes synchronously on the calling task, and once it returns the calling task is suspended. It is possible to immediately resume the task, or escape the continuation in order to complete it afterwards, which will then resume the suspended task.
If `resume(throwing:)` is called on the continuation, this function throws that error.
You must invoke the continuation’s `resume` method exactly once.
Missing to invoke it (eventually) will cause the calling task to remain suspended indefinitely which will result in the task “hanging” as well as being leaked with no possibility to destroy it.
The checked continuation offers detection of misuse, and dropping the last reference to it, without having resumed it will trigger a warning. Resuming a continuation twice is also diagnosed and will cause a crash.
`withCheckedContinuation(function:_:)`
`withUnsafeContinuation(function:_:)`
`withUnsafeThrowingContinuation(function:_:)`
## Continuations

- [Continuation](https://docs.swift.org/latest/documentation/swift/continuation)
- [withContinuation(of:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:_:))
- [withContinuation(of:throwing:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:throwing:_:))
- [CheckedContinuation](https://docs.swift.org/latest/documentation/swift/checkedcontinuation)
- [withCheckedContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(function:_:))
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-13yf6)
- [UnsafeContinuation](https://docs.swift.org/latest/documentation/swift/unsafecontinuation)
- [withUnsafeContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(_:))
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-32nwt)
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-7zhvy)