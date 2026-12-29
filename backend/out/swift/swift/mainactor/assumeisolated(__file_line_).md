
# assumeIsolated(\_:file:line:)

Assume that the current task is executing on the main actor’s serial executor, or stop program execution.
```swift
static func assumeIsolated<T>(_ operation: @MainActor () throws -> T, file: StaticString = #fileID, line: UInt = #line) rethrows -> T where T : Sendable
```

## Parameters

The operation that will be executed if the current context is executing on the MainActor’s serial executor.
The file name to print if the assertion fails. The default is where this method was called.
The line number to print if the assertion fails The default is where this method was called.
## Return Value

The return value of the `operation`
## Discussion

This method allows to *assume and verify* that the currently executing synchronous function is actually executing on the serial executor of the MainActor.
If that is the case, the operation is invoked with an `isolated` version of the actor, allowing synchronous access to actor local state without hopping through asynchronous boundaries.
If the current context is not running on the actor’s serial executor, or if the actor is a reference to a remote actor, this method will crash with a fatal error (similar to [preconditionIsolated(\_:file:line:)](https://docs.swift.org/latest/documentation/swift/mainactor/preconditionisolated(_:file:line:))).
This method can only be used from synchronous functions, as asynchronous functions should instead perform a normal method call to the actor, which will hop task execution to the target actor if necessary.
This check is performed against the MainActor’s serial executor, meaning that if another actor uses the same serial executor–by using [sharedUnownedExecutor](https://docs.swift.org/latest/documentation/swift/mainactor/sharedunownedexecutor) as its own [unownedExecutor](https://docs.swift.org/latest/documentation/swift/actor/unownedexecutor)–this check will succeed, as from a concurrency safety perspective, the serial executor guarantees mutual exclusion of those two actors.
Rethrows the `Error` thrown by the operation if it threw