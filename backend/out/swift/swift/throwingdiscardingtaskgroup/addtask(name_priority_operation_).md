
# addTask(name:priority:operation:)

Adds a child task to the group.
```swift
mutating func addTask(name: String?, priority: TaskPriority? = nil, operation: sending @escaping () async throws -> Void)
```

## Parameters

Human readable name of this task.
The priority of the operation task. Omit this parameter or pass `nil` to inherit the task group’s base priority.
The operation to execute as part of the task group.
## Discussion

This method doesn’t throw an error, even if the child task does. Instead, the corresponding call to `ThrowingTaskGroup.next()` rethrows that error.