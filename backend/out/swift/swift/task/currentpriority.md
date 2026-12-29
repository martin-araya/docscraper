
# currentPriority

The current task’s priority.
```swift
static var currentPriority: TaskPriority { get }
```

## Discussion

If you access this property outside of any task, this queries the system to determine the priority at which the current function is running. If the system can’t provide a priority, this property’s value is `Priority.default`.
## Creating a Task

- [init(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:priority:operation:)-2dll5)
- [init(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:priority:operation:)-43wmk)
- [init(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:executorpreference:priority:operation:)-59bfi)
- [init(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:executorpreference:priority:operation:)-81pay)
- [basePriority](https://docs.swift.org/latest/documentation/swift/task/basepriority)
- [withTaskPriorityEscalationHandler(operation:onPriorityEscalated:)](https://docs.swift.org/latest/documentation/swift/withtaskpriorityescalationhandler(operation:onpriorityescalated:))