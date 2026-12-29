
# add(priority:operation:)

```swift
mutating func add(priority: TaskPriority? = nil, operation: @Sendable @escaping () async -> ChildTaskResult) async -> Bool
```

## Deprecated

- [async(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/async(priority:operation:))
- [asyncUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/asyncunlesscancelled(priority:operation:))
- [spawn(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/spawn(priority:operation:))
- [spawnUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/spawnunlesscancelled(priority:operation:))
- [waitForAll(isolation:)](https://docs.swift.org/latest/documentation/swift/taskgroup/waitforall(isolation:))