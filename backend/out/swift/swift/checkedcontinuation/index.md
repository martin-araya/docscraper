
# CheckedContinuation

A mechanism to interface between synchronous and asynchronous code, logging correctness violations.
```swift
struct CheckedContinuation<T, E> where E : Error
```

## Overview

A *continuation* is an opaque representation of program state. To create a continuation in asynchronous code, call the `withCheckedContinuation(isolation:function:_:)` or `withCheckedThrowingContinuation(isolation:function:_:)` function. To resume the asynchronous task, call the `resume(returning:)`, `resume(throwing:)`, `resume(with:)`, or `resume()` method.
You must call a resume method exactly once on every execution path throughout the program.
Resuming from a continuation more than once is undefined behavior. Never resuming leaves the task in a suspended state indefinitely, and leaks any associated resources. `CheckedContinuation` logs a message if either of these invariants is violated.
`CheckedContinuation` performs runtime checks for missing or multiple resume operations. `UnsafeContinuation` avoids enforcing these invariants at runtime because it aims to be a low-overhead mechanism for interfacing Swift tasks with event loops, delegate methods, callbacks, and other non-`async` scheduling mechanisms. However, during development, the ability to verify that the invariants are being upheld in testing is important. Because both types have the same interface, you can replace one with the other in most circumstances, without making other changes.
## Conforms To

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Continuations

- [Continuation](https://docs.swift.org/latest/documentation/swift/continuation)
- [withContinuation(of:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:_:))
- [withContinuation(of:throwing:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:throwing:_:))
- [withCheckedContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(function:_:))
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-13yf6)
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-2k46m)
- [UnsafeContinuation](https://docs.swift.org/latest/documentation/swift/unsafecontinuation)
- [withUnsafeContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(_:))
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-32nwt)
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-7zhvy)