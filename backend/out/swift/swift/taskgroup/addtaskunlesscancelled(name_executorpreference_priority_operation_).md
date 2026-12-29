
# addTaskUnlessCancelled(name:executorPreference:priority:operation:)

Adds a child task to the group, unless the group has been canceled. Returns a boolean value indicating if the task was successfully added to the group or not.
```swift
mutating func addTaskUnlessCancelled(name: String?, executorPreference taskExecutor: (any TaskExecutor)? = nil, priority: TaskPriority? = nil, operation: sending @escaping () async -> ChildTaskResult) -> Bool
```

## Parameters

Human readable name of this task.
The task executor that the child task should be started on and keep using. Explicitly passing `nil` as the executor preference is equivalent to calling the `addTaskUnlessCancelled` method without a preference, and effectively means to inherit the outer context’s executor preference. You can also pass the [globalConcurrentExecutor](https://docs.swift.org/latest/documentation/swift/globalconcurrentexecutor) global executor explicitly.
The priority of the operation task. Omit this parameter or pass `nil` to inherit the task group’s base priority.
The operation to execute as part of the task group.
## Return Value

`true` if the child task was added to the group; otherwise `false`.
## Adding Tasks to a Task Group

- [addTask(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addtask(priority:operation:))
- [addTask(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addtask(name:priority:operation:))
- [addTask(executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addtask(executorpreference:priority:operation:))
- [addTask(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addtask(name:executorpreference:priority:operation:))
- [addTaskUnlessCancelled(executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addtaskunlesscancelled(executorpreference:priority:operation:))
- [addTaskUnlessCancelled(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addtaskunlesscancelled(name:priority:operation:))
- [addTaskUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addtaskunlesscancelled(priority:operation:))
- [addImmediateTask(name:priority:executorPreference:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addimmediatetask(name:priority:executorpreference:operation:))
- [addImmediateTaskUnlessCancelled(name:priority:executorPreference:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/addimmediatetaskunlesscancelled(name:priority:executorpreference:operation:))