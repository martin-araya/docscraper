
# Executor

A service that can execute jobs.
```swift
protocol Executor : AnyObject, Sendable
```

## Inherits From

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Inherited By

[SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor) · [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor)
## Executors

- [ExecutorJob](https://docs.swift.org/latest/documentation/swift/executorjob)
- [SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor)
- [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor)
- [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob)
- [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority)
- [UnownedSerialExecutor](https://docs.swift.org/latest/documentation/swift/unownedserialexecutor)
- [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor)
- [globalConcurrentExecutor](https://docs.swift.org/latest/documentation/swift/globalconcurrentexecutor)
- [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:))