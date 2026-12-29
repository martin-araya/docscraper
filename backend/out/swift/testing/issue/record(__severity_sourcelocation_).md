
# record(\_:severity:sourceLocation:)

Records an issue that a test encounters while it’s running.
```swift
@discardableResult static func record(_ comment: Comment? = nil, severity: Severity = .error, sourceLocation: SourceLocation = #_sourceLocation) -> Issue
```

## Parameters

A comment describing the expectation.
The severity level of the issue.  The testing library marks the test as failed if the severity is greater than [Issue.Severity.warning](https://docs.swift.org/latest/documentation/testing/issue/severity-swift.enum/warning). The default is [Issue.Severity.error](https://docs.swift.org/latest/documentation/testing/issue/severity-swift.enum/error).
The source location to which the issue should be attributed.
## Return Value

The issue that was recorded.
## Requirements

- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)

## Discussion

Use this function if, while running a test, an issue occurs that cannot be represented as an expectation (using the [expect(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/expect(_:_:sourcelocation:)) or [require(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/require(_:_:sourcelocation:)-5l63q) macros.)