
# hasActiveCancellationShield

Checks if the current task is executing in a scope with a task cancellation shield activated by the [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8) function.
```swift
static var hasActiveCancellationShield: Bool { get }
```

## Discussion

An active task cancellation shield prevents a task’s ability to observe if it was cancelled, i.e. the [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property) property will always return `false` when the task is executing with an active shield.
This property is primarily aimed at  debugging and understanding cancellation behavior in complex call hierarchies, and should not be used in regular control flow.
Returns `true` when executing within a task that has an active cancellation shield.
Cancellation shields are not automatically inherited by child tasks; each child task must install its own shield if needed if it, independently, wanted to ignore cancellation during a specific scope.
[withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
[hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/unsafecurrenttask/hasactivecancellationshield)
## Task Cancellation

- [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property)
- [cancel()](https://docs.swift.org/latest/documentation/swift/task/cancel())
- [checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
- [CancellationError](https://docs.swift.org/latest/documentation/swift/cancellationerror)
- [withTaskCancellationHandler(operation:onCancel:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:))
- [withTaskCancellationHandler(operation:onCancel:isolation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:isolation:))
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-8zlgh)
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)