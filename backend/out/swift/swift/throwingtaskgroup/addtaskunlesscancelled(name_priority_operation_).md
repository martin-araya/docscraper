
# addTaskUnlessCancelled(name:priority:operation:)

Adds a child task to the group, unless the group has been canceled. Returns a boolean value indicating if the task was successfully added to the group or not.
```swift
mutating func addTaskUnlessCancelled(name: String?, priority: TaskPriority? = nil, operation: sending @escaping () async throws -> ChildTaskResult) -> Bool
```

## Parameters

Human readable name of this task.
The priority of the operation task. Omit this parameter or pass `nil` to inherit the task group’s base priority.
The operation to execute as part of the task group.
## Return Value

`true` if the child task was added to the group; otherwise `false`.
## Discussion

This method doesn’t throw an error, even if the child task does. Instead, the corresponding call to `ThrowingTaskGroup.next()` rethrows that error.
## Adding Tasks to a Throwing Task Group

- [addTask(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(priority:operation:))
- [addTask(executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(executorpreference:priority:operation:))
- [addTask(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(name:priority:operation:))
- [addTask(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtask(name:executorpreference:priority:operation:))
- [addTaskUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(priority:operation:))
- [addTaskUnlessCancelled(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(name:executorpreference:priority:operation:))
- [addTaskUnlessCancelled(executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addtaskunlesscancelled(executorpreference:priority:operation:))
- [addImmediateTask(name:priority:executorPreference:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addimmediatetask(name:priority:executorpreference:operation:))
- [addImmediateTaskUnlessCancelled(name:priority:executorPreference:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/addimmediatetaskunlesscancelled(name:priority:executorpreference:operation:))