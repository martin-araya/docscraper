
# ExecutorJob

A unit of schedulable work.
```swift
@frozen struct ExecutorJob
```

## Overview

Unless you’re implementing a scheduler, you don’t generally interact with jobs directly.
## Conforms To

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Executors

- [Executor](https://docs.swift.org/latest/documentation/swift/executor)
- [SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor)
- [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor)
- [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob)
- [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority)
- [UnownedSerialExecutor](https://docs.swift.org/latest/documentation/swift/unownedserialexecutor)
- [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor)
- [globalConcurrentExecutor](https://docs.swift.org/latest/documentation/swift/globalconcurrentexecutor)
- [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:))