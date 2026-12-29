
# UnownedSerialExecutor

An unowned reference to a serial executor (a `SerialExecutor` value).
```swift
@frozen struct UnownedSerialExecutor
```

## Overview

This is an optimized type used internally by the core scheduling operations.  It is an unowned reference to avoid unnecessary reference-counting work even when working with actors abstractly. Generally there are extra constraints imposed on core operations in order to allow this.  For example, keeping an actor alive must also keep the actor’s associated executor alive; if they are different objects, the executor must be referenced strongly by the actor.
## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Executors

- [Executor](https://docs.swift.org/latest/documentation/swift/executor)
- [ExecutorJob](https://docs.swift.org/latest/documentation/swift/executorjob)
- [SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor)
- [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor)
- [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob)
- [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority)
- [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor)
- [globalConcurrentExecutor](https://docs.swift.org/latest/documentation/swift/globalconcurrentexecutor)
- [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:))