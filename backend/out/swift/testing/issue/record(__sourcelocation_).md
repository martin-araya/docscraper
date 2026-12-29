
# record(\_:sourceLocation:)

Records an issue that a test encounters while it’s running.
```swift
@discardableResult static func record(_ comment: Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation) -> Issue
```

## Parameters

A comment describing the expectation.
The source location to which the issue should be attributed.
## Return Value

The issue that was recorded.
## Discussion

Use this function if, while running a test, an issue occurs that cannot be represented as an expectation (using the [expect(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/expect(_:_:sourcelocation:)) or [require(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/require(_:_:sourcelocation:)-5l63q) macros.)