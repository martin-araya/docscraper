
# cancel()

Cancel the current task.
```swift
func cancel()
```

## Discussion

The task will be immediately cancelled and cancellation will propagate towards any child tasks it has.
### Interaction with Task Cancellation Shields

Note that cancellation may not be observed if a task is currently executing with an active task cancellation shield. Refer to cancellation shield documentation for detailed semantics.
[withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
[hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)