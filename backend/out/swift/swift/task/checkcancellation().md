
# checkCancellation()

Throws an error if the task was canceled.
```swift
static func checkCancellation() throws
```

## Discussion

The error is always an instance of `CancellationError`.
`isCancelled()`
## Task Cancellation

- [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property)
- [cancel()](https://docs.swift.org/latest/documentation/swift/task/cancel())
- [CancellationError](https://docs.swift.org/latest/documentation/swift/cancellationerror)
- [withTaskCancellationHandler(operation:onCancel:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:))
- [withTaskCancellationHandler(operation:onCancel:isolation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:isolation:))
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-8zlgh)
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
- [hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)