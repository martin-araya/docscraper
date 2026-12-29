
# isCancelled

A Boolean value that indicates whether the current task was canceled.
```swift
var isCancelled: Bool { get }
```

## Discussion

After the value of this property becomes `true`, it remains `true` indefinitely. There is no way to uncancel a task.
This property returns the actual cancellation state of the task, regardless of whether a cancellation shield is active. Use [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property) (the static property) if you need cancellation checking that respects active shields.
### Instance property isCancelled ignores Task Cancellation Shields

The instance property `task.isCancelled` is not contextual and therefore does not respect cancellation shields. If a task was cancelled and is executing with an active cancellation shield, this property will return the *actual* cancellation status of the specific task.
It is possible to determine if a shield is active and then actively determine that the cancelled status should be temporarily ignored by using this pair of APIs:
```swift
withUnsafeCurrentTask { unsafeTask in
  if unsafeTask.hasActiveCancellationShield {
    false
  } else {
    unsafeTask.isCancelled
  }
}
```

Which is equivalent to the contextually aware static `Task.isCancelled` property:
```swift
// Contextually aware, and equivalent to the snippet using UnsafeCurrentTask:
Task.isCancelled
```

Prefer using [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property) (the static property) in most situations when checking the cancellation status from inside the task.
[isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property)
[checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
[hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)
[withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)