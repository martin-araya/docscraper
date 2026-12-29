
# addTaskUnlessCancelled(name:priority:operation:)

Adds a child task to the group, unless the group has been canceled. Returns a boolean value indicating if the task was successfully added to the group or not.
```swift
mutating func addTaskUnlessCancelled(name: String?, priority: TaskPriority? = nil, operation: sending @escaping () async -> Void) -> Bool
```

## Parameters

Human readable name of this task.
The priority of the operation task. Omit this parameter or pass `nil` to inherit the task group’s base priority.
The operation to execute as part of the task group.
## Return Value

`true` if the child task was added to the group; otherwise `false`.