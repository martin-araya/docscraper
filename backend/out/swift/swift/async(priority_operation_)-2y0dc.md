
# async(priority:operation:)

Deprecated, available only for source compatibility reasons.
```swift
@discardableResult func async<Success>(priority: TaskPriority? = nil, operation: @Sendable @escaping () async throws -> Success) -> Task<Success, Error> where Success : Sendable
```

## Deprecated Functions

- [async(priority:operation:)](https://docs.swift.org/latest/documentation/swift/async(priority:operation:)-684z0)
- [asyncDetached(priority:operation:)](https://docs.swift.org/latest/documentation/swift/asyncdetached(priority:operation:)-6wbk6)
- [asyncDetached(priority:operation:)](https://docs.swift.org/latest/documentation/swift/asyncdetached(priority:operation:)-79mp7)
- [asyncDetached(priority:operation:)](https://docs.swift.org/latest/documentation/swift/asyncdetached(priority:operation:)-79mp7)
- [detach(priority:operation:)](https://docs.swift.org/latest/documentation/swift/detach(priority:operation:)-2h9ty)
- [detach(priority:operation:)](https://docs.swift.org/latest/documentation/swift/detach(priority:operation:)-4948v)