
# withContinuation(of:throwing:\_:)

Invokes the passed in closure with a non-copyable continuation for the current task.
```swift
nonisolated(nonsending) func withContinuation<Success, Failure>(of: Success.Type = Success.self, throwing: Failure.Type, _ body: (consuming Continuation<Success, Failure>) -> Void) async throws(Failure) -> sending Success where Failure : Error, Success : ~Copyable
```

## Parameters

The `Success` type returned by the continuation
The `Failure` type that may be thrown
A closure that takes a `Continuation` parameter
## Return Value

The value the continuation is resumed with
## Discussion

The body of the closure executes synchronously on the calling task, and once it returns the calling task is suspended. It is possible to immediately resume the task, or escape the continuation in order to complete it afterwards, which will then resume the suspended task.
You must invoke the continuation’s `resume` method exactly once. The continuation is a noncopyable type, and therefore multiple resume calls are prevented at compile time (as resuming the continuation consumes it). However, if the continuation is dropped without being resumed, the program traps.
## Continuations

- [Continuation](https://docs.swift.org/latest/documentation/swift/continuation)
- [withContinuation(of:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:_:))
- [CheckedContinuation](https://docs.swift.org/latest/documentation/swift/checkedcontinuation)
- [withCheckedContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(function:_:))
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-13yf6)
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-2k46m)
- [UnsafeContinuation](https://docs.swift.org/latest/documentation/swift/unsafecontinuation)
- [withUnsafeContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(_:))
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-32nwt)
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-7zhvy)