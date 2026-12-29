
# record(\_:\_:sourceLocation:)

Record a new issue when a running test unexpectedly catches an error.
```swift
@discardableResult static func record(_ error: any Error, _ comment: Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation) -> Issue
```

## Parameters

The error that caused the issue.
A comment describing the expectation.
The source location to which the issue should be attributed.
## Return Value

The issue that was recorded.
## Discussion

This function can be used if an unexpected error is caught while running a test and it should be treated as a test failure. If an error is thrown from a test function, it is automatically recorded as an issue and this function does not need to be used.