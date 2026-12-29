
# assertIsolated(\_:file:line:)

Stops program execution if the current task is not executing on this actor’s serial executor.
```swift
@backDeployed(before: macOS 14.0, iOS 17.0, watchOS 10.0, tvOS 17.0)
nonisolated func assertIsolated(_ message: @autoclosure () -> String = String(), file: StaticString = #fileID, line: UInt = #line)
```

## Parameters

The message to print if the assertion fails.
The file name to print if the assertion fails. The default is where this method was called.
The line number to print if the assertion fails The default is where this method was called.
## Discussion

This function’s effect varies depending on the build flag used:
- In playgrounds and `-Onone` builds (the default for Xcode’s Debug configuration), stops program execution in a debuggable state after printing `message`.
- In `-O` builds (the default for Xcode’s Release configuration), the isolation check is not performed and there are no effects.

This check is performed against the actor’s serial executor, meaning that / if another actor uses the same serial executor–by using that actor’s serial executor as its own [unownedExecutor](https://docs.swift.org/latest/documentation/swift/actor/unownedexecutor)–this check will succeed , as from a concurrency safety perspective, the serial executor guarantees mutual exclusion of those two actors.