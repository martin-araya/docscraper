
# withUnsafeContinuation(\_:)

Invokes the passed in closure with a unsafe continuation for the current task.
```swift
nonisolated(nonsending) func withUnsafeContinuation<T>(_ fn: (UnsafeContinuation<T, Never>) -> Void) async -> sending T
```

## Parameters

A closure that takes an `UnsafeContinuation` parameter.
## Return Value

The value continuation is resumed with.
## Discussion

The body of the closure executes synchronously on the calling task, and once it returns the calling task is suspended. It is possible to immediately resume the task, or escape the continuation in order to complete it afterwards, which will then resume the suspended task.
You must invoke the continuation’s `resume` method exactly once.
Missing to invoke it (eventually) will cause the calling task to remain suspended indefinitely which will result in the task “hanging” as well as being leaked with no possibility to destroy it.
Unlike the “checked” continuation variant, the `UnsafeContinuation` does not detect or diagnose any kind of misuse, so you need to be extra careful to avoid calling `resume` twice or forgetting to call resume before letting go of the continuation object.
`withUnsafeThrowingContinuation(function:_:)`
`withCheckedContinuation(function:_:)`
`withCheckedThrowingContinuation(function:_:)`
## Continuations

- [Continuation](https://docs.swift.org/latest/documentation/swift/continuation)
- [withContinuation(of:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:_:))
- [withContinuation(of:throwing:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:throwing:_:))
- [CheckedContinuation](https://docs.swift.org/latest/documentation/swift/checkedcontinuation)
- [withCheckedContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(function:_:))
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-13yf6)
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-2k46m)
- [UnsafeContinuation](https://docs.swift.org/latest/documentation/swift/unsafecontinuation)
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-32nwt)
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-7zhvy)