
# addImmediateTaskUnlessCancelled(name:priority:executorPreference:operation:)

Add a child task to the group and immediately start running it in the context of the calling thread/task.
```swift
mutating func addImmediateTaskUnlessCancelled(name: String? = nil, priority: TaskPriority? = nil, executorPreference taskExecutor: consuming (any TaskExecutor)? = nil, operation: sending @escaping () async throws -> ChildTaskResult) -> Bool
```

## Parameters

Human readable name of this task.
The priority of the operation task. Omit this parameter or pass `nil` to inherit the task group’s base priority.
The task executor that the child task should be started on and keep using. Explicitly passing `nil` as the executor preference is equivalent to calling the `addImmediateTaskUnlessCancelled` method without a preference, and effectively means to inherit the outer context’s executor preference. You can also pass the [globalConcurrentExecutor](https://docs.swift.org/latest/documentation/swift/globalconcurrentexecutor) global executor explicitly.
The operation to execute as part of the task group.
## Return Value

`true` if the child task was added to the group; otherwise `false`.
## Discussion

This function *starts* the created task on the calling context. The task will continue executing on the caller’s context until it suspends, and after suspension will resume on the adequate executor. For a nonisolated operation this means running on the global concurrent pool, and on an isolated operation it means the appropriate executor of that isolation context.
As indicated by the lack of `async` on this method, this method does *not* suspend, and instead takes over the calling task’s (thread’s) execution in a synchronous manner.
Other than the execution semantics discussed above, the created task is semantically equivalent to its basic version which can be created using [addTask(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(priority:operation:)).
## Adding Tasks to a Throwing Task Group

- [addTask(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(priority:operation:))
- [addTask(executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(executorpreference:priority:operation:))
- [addTask(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(name:priority:operation:))
- [addTask(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(name:executorpreference:priority:operation:))
- [addTaskUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(priority:operation:))
- [addTaskUnlessCancelled(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(name:executorpreference:priority:operation:))
- [addTaskUnlessCancelled(executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(executorpreference:priority:operation:))
- [addTaskUnlessCancelled(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(name:priority:operation:))
- [addImmediateTask(name:priority:executorPreference:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addimmediatetask(name:priority:executorpreference:operation:))