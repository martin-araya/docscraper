
# unownedTaskExecutor

The current [TaskExecutor](https://docs.swift.org/latest/documentation/swift/taskexecutor) preference, if this task has one configured.
```swift
var unownedTaskExecutor: UnownedTaskExecutor? { get }
```

## Discussion

The executor may be used to compare for equality with an expected executor preference.
The lifetime of an executor is not guaranteed by an [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor), so accessing it must be handled with great case – and the program must use other means to guarantee the executor remains alive while it is in use.