
# isCancelled

A Boolean value that indicates whether the task should stop executing.
```swift
static var isCancelled: Bool { get }
```

## Discussion

After the value of this property becomes `true`, it remains `true` indefinitely. There is no way to uncancel a task.
### Interaction with Task Cancellation Shields

Cancellation may be suppressed by an active task cancellation shield ([withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)), which may cause `isCancelled` to return `false` even though the task has been cancelled externally.
[checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
[withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
## Task Cancellation

- [cancel()](https://docs.swift.org/latest/documentation/swift/task/cancel())
- [checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
- [CancellationError](https://docs.swift.org/latest/documentation/swift/cancellationerror)
- [withTaskCancellationHandler(operation:onCancel:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:))
- [withTaskCancellationHandler(operation:onCancel:isolation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:isolation:))
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-8zlgh)
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
- [hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)