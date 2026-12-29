
# yield()

Suspends the current task and allows other tasks to execute.
```swift
static func yield() async
```

## Discussion

A task can voluntarily suspend itself in the middle of a long-running operation that doesn’t contain any suspension points, to let other tasks run for a while before execution returns to this task.
If this task is the highest-priority task in the system, the executor immediately resumes execution of the same task. As such, this method isn’t necessarily a way to avoid resource starvation.
## Suspending Execution

- [sleep(nanoseconds:)](https://docs.swift.org/latest/documentation/swift/task/sleep(nanoseconds:))
- [sleep(for:tolerance:clock:)](https://docs.swift.org/latest/documentation/swift/task/sleep(for:tolerance:clock:))
- [sleep(until:tolerance:clock:)](https://docs.swift.org/latest/documentation/swift/task/sleep(until:tolerance:clock:))