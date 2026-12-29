
# init(name:priority:operation:)

Runs the given throwing operation asynchronously as part of a new *unstructured* top-level task.
```swift
@discardableResult init(name: String? = nil, priority: TaskPriority? = nil, operation: sending @escaping () async throws -> Success)
```

## Parameters

Human readable name of the task.
The priority of the operation task.
The operation to perform.
## Return Value

A reference to the task.
## Discussion

If the `operation` throws an error, it is caught by the `Task` and will be rethrown only when the task’s `value` is awaited. Take care to not accidentally dismiss errors by not awaiting on the task’s resulting value.
You need to keep a reference to the task if you want to cancel it by calling the `Task.cancel()` method. Discarding your reference to a task doesn’t implicitly cancel that task, it only makes it impossible for you to explicitly cancel the task.
## Creating a Task

- [init(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:priority:operation:)-2dll5)
- [init(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:executorpreference:priority:operation:)-59bfi)
- [init(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:executorpreference:priority:operation:)-81pay)
- [currentPriority](https://docs.swift.org/latest/documentation/swift/task/currentpriority)
- [basePriority](https://docs.swift.org/latest/documentation/swift/task/basepriority)
- [withTaskPriorityEscalationHandler(operation:onPriorityEscalated:)](https://docs.swift.org/latest/documentation/swift/withtaskpriorityescalationhandler(operation:onpriorityescalated:))