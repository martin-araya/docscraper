
# CancellationError

An error that indicates a task was canceled.
```swift
struct CancellationError
```

## Overview

This error is also thrown automatically by `Task.checkCancellation()`, if the current task has been canceled.
## Conforms To

[Error](https://docs.swift.org/latest/documentation/swift/error) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Task Cancellation

- [isCancelled](https://docs.swift.org/latest/documentation/swift/task/iscancelled-swift.type.property)
- [cancel()](https://docs.swift.org/latest/documentation/swift/task/cancel())
- [checkCancellation()](https://docs.swift.org/latest/documentation/swift/task/checkcancellation())
- [withTaskCancellationHandler(operation:onCancel:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:))
- [withTaskCancellationHandler(operation:onCancel:isolation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationhandler(operation:oncancel:isolation:))
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-8zlgh)
- [withTaskCancellationShield(operation:)](https://docs.swift.org/latest/documentation/swift/withtaskcancellationshield(operation:)-2lzl8)
- [hasActiveCancellationShield](https://docs.swift.org/latest/documentation/swift/task/hasactivecancellationshield)