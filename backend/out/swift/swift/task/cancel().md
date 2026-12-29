
# cancel()

Cancels this task.
```swift
func cancel()
```

## Discussion

Cancelling a task has three primary effects:
- It flags the task as canceled.
- It causes any active cancellation handlers on the task to run, once.
- It cancels any child tasks and task groups of the task, including those created in the future. If those tasks have cancellation handlers, they also are triggered.

Task cancellation is cooperative and idempotent.
Cancelling a task does not automatically cause arbitrary functions on the task to stop running or throw errors. A function *may* choose to react to cancellation by ending its work early, and it is conventional to signal that to callers by throwing `CancellationError`. However, a function that doesn’t specifically check for cancellation will run to completion normally, even if the task it is running on is canceled. However, that function might still end early if it calls other code that handles cancellation by throwing and that function doesn’t handle the error.
It’s safe to cancel a task from any task or thread. It’s safe for multiple tasks or threads to cancel the same task at the same time. Cancelling a task that has already been canceled has no additional effect.
`cancel` may need to acquire locks and synchronously run arbitrary cancellation-handler code associated with the canceled task. To reduce the risk of deadlock, it is recommended that callers release any locks they might be holding before they call cancel.
If the task has already run past the last point where it could have performed a cancellation check, cancelling it may have no observable effects.
`Task.checkCancellation()`
`withTaskCancellationHandler(operation:onCancel:isolation:)`
## Task Cancellation

- [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property)
- [checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
- [CancellationError](https://docs.swift.org/latest/documentation/swift/cancellationerror)
- [withTaskCancellationHandler(operation:onCancel:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:))
- [withTaskCancellationHandler(operation:onCancel:isolation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:isolation:))
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-8zlgh)
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
- [hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)