
# Continuation

A mechanism to interface between synchronous and asynchronous code, which enforces that the continuation is resumed exactly once.
```swift
@frozen struct Continuation<Success, Failure> where Failure : Error, Success : ~Copyable
```

## Overview

Unlike `CheckedContinuation`, which detects misuse at runtime, `Continuation` uses non-copyable semantics to enforce correct usage.
The continuation must only ever be resumed **exactly-once**. The compiler will prevent attempts from resuming the continuation more than once.
If a `Continuation` is destroyed without being resumed, the program traps with a diagnostic message indicating where the continuation was created. Because it is noncopyable, the compiler prevents accidental copies, and the `consuming` resume methods ensure the continuation can only be used once.
To create a continuation call [withContinuation(of:throwing:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:throwing:_:)).
To resume the task, suspended on a continuation, call [resume(returning:)](https://docs.swift.org/latest/documentation/swift/continuation/resume(returning:)-5fa8w), [resume(throwing:)](https://docs.swift.org/latest/documentation/swift/continuation/resume(throwing:)), [resume(with:)](https://docs.swift.org/latest/documentation/swift/continuation/resume(with:)), or [resume()](https://docs.swift.org/latest/documentation/swift/continuation/resume()).
[CheckedContinuation](https://docs.swift.org/latest/documentation/swift/checkedcontinuation)
## Conforms To

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Continuations

- [withContinuation(of:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:_:))
- [withContinuation(of:throwing:\_:)](https://docs.swift.org/latest/documentation/swift/withcontinuation(of:throwing:_:))
- [CheckedContinuation](https://docs.swift.org/latest/documentation/swift/checkedcontinuation)
- [withCheckedContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(function:_:))
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-13yf6)
- [withCheckedThrowingContinuation(function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(function:_:)-2k46m)
- [UnsafeContinuation](https://docs.swift.org/latest/documentation/swift/unsafecontinuation)
- [withUnsafeContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(_:))
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-32nwt)
- [withUnsafeThrowingContinuation(\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(_:)-7zhvy)