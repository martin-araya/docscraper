
# KnownIssueMatcher

A function that is used to match known issues.
```swift
typealias KnownIssueMatcher = @Sendable (_ issue: Issue) -> Bool
```

## Parameters

The issue to match.
## Return Value

Whether or not `issue` is known to occur.
## Recording known issues in tests

- [withKnownIssue(\_:isIntermittent:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:sourcelocation:_:))
- [withKnownIssue(\_:isIntermittent:isolation:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:isolation:sourcelocation:_:))
- [withKnownIssue(\_:isIntermittent:sourceLocation:\_:when:matching:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:sourcelocation:_:when:matching:))
- [withKnownIssue(\_:isIntermittent:isolation:sourceLocation:\_:when:matching:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:isolation:sourcelocation:_:when:matching:))