
# basePriority

The current task’s base priority.
```swift
static var basePriority: TaskPriority? { get }
```

## Discussion

If you access this property outside of any task, this returns nil
## Creating a Task

- [init(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:priority:operation:)-2dll5)
- [init(name:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:priority:operation:)-43wmk)
- [init(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:executorpreference:priority:operation:)-59bfi)
- [init(name:executorPreference:priority:operation:)](https://docs.swift.org/latest/documentation/swift/task/init(name:executorpreference:priority:operation:)-81pay)
- [currentPriority](https://docs.swift.org/latest/documentation/swift/task/currentpriority)
- [withTaskPriorityEscalationHandler(operation:onPriorityEscalated:)](https://docs.swift.org/latest/documentation/swift/withtaskpriorityescalationhandler(operation:onpriorityescalated:))