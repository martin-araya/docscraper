
# sleep(for:tolerance:clock:)

Suspends the current task for the given duration.
```swift
static func sleep<C>(for duration: C.Instant.Duration, tolerance: C.Instant.Duration? = nil, clock: C = .continuous) async throws where C : Clock
```

## Discussion

If the task is canceled before the time ends, this function throws `CancellationError`.
This function doesn’t block the underlying thread.
```swift
  try await Task.sleep(for: .seconds(3))
```

## Suspending Execution

- [yield()](https://docs.swift.org/latest/documentation/swift/task/yield())
- [sleep(nanoseconds:)](https://docs.swift.org/latest/documentation/swift/task/sleep(nanoseconds:))
- [sleep(until:tolerance:clock:)](https://docs.swift.org/latest/documentation/swift/task/sleep(until:tolerance:clock:))