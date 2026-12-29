
# Issue.Kind.errorCaught(\_:)

An issue due to an `Error` being thrown by a test function and caught by the testing library.
```swift
indirect case errorCaught(_: any Error)
```

## Parameters

The error which was associated with this issue.