
# sleep(nanoseconds:)

Suspends the current task for at least the given duration in nanoseconds.
```swift
static func sleep(nanoseconds duration: UInt64) async throws
```

## Discussion

If the task is canceled before the time ends, this function throws `CancellationError`.
This function doesn’t block the underlying thread.
## Suspending Execution

- [yield()](https://docs.swift.org/latest/documentation/swift/task/yield())
- [sleep(for:tolerance:clock:)](https://docs.swift.org/latest/documentation/swift/task/sleep(for:tolerance:clock:))
- [sleep(until:tolerance:clock:)](https://docs.swift.org/latest/documentation/swift/task/sleep(until:tolerance:clock:))