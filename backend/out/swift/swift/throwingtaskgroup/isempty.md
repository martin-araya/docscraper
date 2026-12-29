
# isEmpty

A Boolean value that indicates whether the group has any remaining tasks.
```swift
var isEmpty: Bool { get }
```

## Return Value

`true` if the group has no pending tasks; otherwise `false`.
## Discussion

At the start of the body of a `withThrowingTaskGroup(of:returning:body:)` call, the task group is always empty.
It’s guaranteed to be empty when returning from that body because a task group waits for all child tasks to complete before returning.
## Accessing Individual Results

- [next()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/next())
- [nextResult()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/nextresult())
- [next(isolation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/next(isolation:))
- [waitForAll()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/waitforall())