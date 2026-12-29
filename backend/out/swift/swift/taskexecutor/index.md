
# TaskExecutor

An executor that may be used as preferred executor by a task.
```swift
protocol TaskExecutor : Executor
```

### Impact of setting a task executor preference

By default, without setting a task executor preference, nonisolated asynchronous functions, as well as methods declared on default actors – that is actors which do not require a specific executor – execute on Swift’s default global concurrent executor. This is an executor shared by the entire runtime to execute any work which does not have strict executor requirements.
By setting a task executor preference, either with a [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:)) or creating a task with a preference – using `Task(executorPreference:)` or `group.addTask(executorPreference:)` – the task and all of its child tasks (unless a new preference is set) will be preferring to execute on the provided task executor.
Unstructured tasks do not inherit the task executor.
## Inherits From

[Executor](https://docs.swift.org/latest/documentation/swift/executor) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Executors

- [Executor](https://docs.swift.org/latest/documentation/swift/executor)
- [ExecutorJob](https://docs.swift.org/latest/documentation/swift/executorjob)
- [SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor)
- [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob)
- [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority)
- [UnownedSerialExecutor](https://docs.swift.org/latest/documentation/swift/unownedserialexecutor)
- [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor)
- [globalConcurrentExecutor](https://docs.swift.org/latest/documentation/swift/globalconcurrentexecutor)
- [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:))