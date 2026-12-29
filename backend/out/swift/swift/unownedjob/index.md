
# UnownedJob

A unit of schedulable work.
```swift
@frozen struct UnownedJob
```

## Overview

Unless you’re implementing a scheduler, you don’t generally interact with jobs directly.
An `UnownedJob` must be eventually run *exactly once* using `runSynchronously(on:)`. Not doing so is effectively going to leak and “hang” the work that the job represents (e.g. a [Task](https://docs.swift.org/latest/documentation/swift/task)).
## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Executors

- [Executor](https://docs.swift.org/latest/documentation/swift/executor)
- [ExecutorJob](https://docs.swift.org/latest/documentation/swift/executorjob)
- [SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor)
- [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor)
- [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority)
- [UnownedSerialExecutor](https://docs.swift.org/latest/documentation/swift/unownedserialexecutor)
- [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor)
- [globalConcurrentExecutor](https://docs.swift.org/latest/documentation/swift/globalconcurrentexecutor)
- [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:))