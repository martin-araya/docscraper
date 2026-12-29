
# globalConcurrentExecutor

The global concurrent executor that is used by default for Swift Concurrency tasks.
```swift
@diagnose(UselessAvailabilityCheck, as: ignored) var globalConcurrentExecutor: any TaskExecutor { get }
```

## Discussion

The executor’s implementation is platform dependent. By default it uses a fixed size pool of threads and should not be used for blocking operations which do not guarantee forward progress as doing so may prevent other tasks from being executed and render the system unresponsive.
You may pass this executor explicitly to a [Task](https://docs.swift.org/latest/documentation/swift/task) initializer as a task executor preference, in order to ensure and document that task be executed on the global executor, instead e.g. inheriting the enclosing actor’s executor. Refer to [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:)) for a detailed discussion of task executor preferences.
Customizing the global concurrent executor is currently not supported.
## Executors

- [Executor](https://docs.swift.org/latest/documentation/swift/executor)
- [ExecutorJob](https://docs.swift.org/latest/documentation/swift/executorjob)
- [SerialExecutor](https://docs.swift.org/latest/documentation/swift/serialexecutor)
- [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor)
- [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob)
- [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority)
- [UnownedSerialExecutor](https://docs.swift.org/latest/documentation/swift/unownedserialexecutor)
- [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor)
- [withTaskExecutorPreference(\_:isolation:operation:)](https://docs.swift.org/latest/documentation/swift/withtaskexecutorpreference(_:isolation:operation:))