
# isCancelled

A Boolean value that indicates whether the task should stop executing.
```swift
var isCancelled: Bool { get }
```

## Discussion

After the value of this property becomes `true`, it remains `true` indefinitely. There is no way to uncancel a task.
This property returns the actual cancellation state of the task, regardless of whether a cancellation shield is active. Use [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property) (the static property) if you need cancellation checking that respects active shields.
### Instance property isCancelled ignores Task Cancellation Shields

The instance property [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.property) is not contextual and therefore does not respect cancellation shields. If a task was cancelled and is executing with an active cancellation shield, these properties will return the *actual* cancellation status of the specific task.
Prefer using [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property) (the static property) in most situations when checking the cancellation status from inside the task.
\`\`\`Task/isCancelled-type.property\`\`
[checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
[hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)
[withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
## Canceling Tasks

- [CancellationError](https://docs.swift.org/latest/documentation/swift/cancellationerror)
- [cancel()](https://docs.swift.org/latest/documentation/swift/task/cancel())
- [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property)
- [checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
- [withTaskCancellationHandler(operation:onCancel:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:))
- [withTaskCancellationHandler(operation:onCancel:isolation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:isolation:))