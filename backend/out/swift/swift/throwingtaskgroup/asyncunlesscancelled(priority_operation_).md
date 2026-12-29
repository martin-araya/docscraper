
# asyncUnlessCancelled(priority:operation:)

```swift
mutating func asyncUnlessCancelled(priority: TaskPriority? = nil, operation: @Sendable @escaping () async throws -> ChildTaskResult) -> Bool
```

## Deprecated

- [add(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/add(priority:operation:))
- [async(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/async(priority:operation:))
- [nextResult(isolation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/nextresult(isolation:))
- [spawn(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/spawn(priority:operation:))
- [spawnUnlessCancelled(priority:operation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/spawnunlesscancelled(priority:operation:))
- [waitForAll(isolation:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/waitforall(isolation:))