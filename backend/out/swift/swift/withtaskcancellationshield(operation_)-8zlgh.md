
# withTaskCancellationShield(operation:)

Enters a scope in which a task cancellation shield is active.
```swift
nonisolated(nonsending) func withTaskCancellationShield<Value, Failure>(operation: nonisolated(nonsending)) async throws(Failure) -> Value where Failure : Error
```

## Discussion

Cancellation shields are primarily used to ensure some cleanup code will definitely run, even if the context in which the cleanup functions are called from is a cancelled task, and the functions may otherwise return early (due to observing the cancellation of the current task).
For example, a resource cleanup function might internally check for cancellation, which could cause it to skip important cleanup work:
```swift
let resource = await makeResource()
defer {
  await withTaskCancellationShield {
    await resource.finish() // runs to completion, even if task was cancelled earlier
  }
}

struct Resource {
  func finish() {
    guard !Task.isCancelled() else { return } // returns early if task was cancelled!
    // real work happens here
  }
```

While inside a cancellation shield, `Task.isCancelled` returns `false` and `Task.checkCancellation()` does not throw, even if the surrounding task has been cancelled. Similarly task cancellation handlers do not trigger while executing in a shielded block of code.
Once the shield scope exits, the task’s actual cancellation status becomes observable again. Cancellation shields to not prevent the task from becoming cancelled, but only prevent observing the cancellation while executing inside a shielded scope.
Cancellation shields also prevent cancellation from propagating to child tasks created within the shielded scope:
```swift
let task = Task {
  withUnsafeCurrentTask { $0?.cancel() } // cancel the task

  await withTaskCancellationShield {
    // Child tasks created here do NOT observe the parent's cancellation
    // and therefore start as not cancelled. They can be individually cancelled though.
    await withTaskGroup(of: Void.self) { group in
      group.addTask {
        print(Task.isCancelled) // false
      }
      for await _ in group {}

      group.cancelAll() // explicitly cancelling the group does cancel child tasks of the group
      group.addTask {
        print(Task.isCancelled) // true
      }
    }
  }
}
```

Note that shielding the `addTask` call itself does not shield the child task:
```swift
await withTaskGroup(of: Void.self) { group in
  group.cancelAll()
  withTaskCancellationShield {
    group.addTask { print(Task.isCancelled) } // true - child IS cancelled
  }
  group.addTask {
    withTaskCancellationShield { print(Task.isCancelled) } // false - shielded inside child
  }
}
```

## Task Cancellation

- [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property)
- [cancel()](https://docs.swift.org/latest/documentation/swift/task/cancel())
- [checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
- [CancellationError](https://docs.swift.org/latest/documentation/swift/cancellationerror)
- [withTaskCancellationHandler(operation:onCancel:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:))
- [withTaskCancellationHandler(operation:onCancel:isolation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:isolation:))
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
- [hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)