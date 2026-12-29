
# isCancelled

A Boolean value that indicates whether the group was canceled.
```swift
var isCancelled: Bool { get }
```

## Discussion

To cancel a group, call the `ThrowingTaskGroup.cancelAll()` method.
If the task that’s currently running this group is canceled, the group is also implicitly canceled, which is also reflected in this property’s value.
### Interaction with task cancellation shields

Cancellation may be suppressed by an active task cancellation shield ([withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)), which may cause `isCancelled` to return `false` even though the task has been cancelled externally.
[withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
## Canceling Tasks

- [cancelAll()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/cancelall())