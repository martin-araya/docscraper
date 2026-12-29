
# sleep(until:tolerance:clock:)

Suspends the current task until the given deadline within a tolerance.
```swift
static func sleep<C>(until deadline: C.Instant, tolerance: C.Instant.Duration? = nil, clock: C = .continuous) async throws where C : Clock
```

## Discussion

If the task is canceled before the time ends, this function throws `CancellationError`.
This function doesn’t block the underlying thread.
```swift
  try await Task.sleep(until: .now + .seconds(3))
```

## Suspending Execution

- [yield()](https://docs.swift.org/latest/documentation/swift/task/yield())
- [sleep(nanoseconds:)](https://docs.swift.org/latest/documentation/swift/task/sleep(nanoseconds:))
- [sleep(for:tolerance:clock:)](https://docs.swift.org/latest/documentation/swift/task/sleep(for:tolerance:clock:))