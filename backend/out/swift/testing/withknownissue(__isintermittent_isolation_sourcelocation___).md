
# withKnownIssue(\_:isIntermittent:isolation:sourceLocation:\_:)

Invoke a function that has a known issue that is expected to occur during its execution.
```swift
func withKnownIssue(_ comment: Comment? = nil, isIntermittent: Bool = false, isolation: isolated (any Actor)? = #isolation, sourceLocation: SourceLocation = #_sourceLocation, _ body: () async throws -> Void) async
```

## Parameters

An optional comment describing the known issue.
Whether or not the known issue occurs intermittently. If this argument is `true` and the known issue does not occur, no secondary issue is recorded.
The actor to which `body` is isolated, if any.
The source location to which any recorded issues should be attributed.
The function to invoke.
## Requirements

- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)

## Discussion

Use this function when a test is known to record one or more issues that should not cause the test to fail. For example:
```swift
@Test func example() {
  await withKnownIssue {
    try await flakyCall()
  }
}
```

Because all errors thrown by `body` are caught as known issues, this function is not throwing. If only some errors or issues are known to occur while others should continue to cause test failures, use [withKnownIssue(\_:isIntermittent:isolation:sourceLocation:\_:when:matching:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:isolation:sourcelocation:_:when:matching:)) instead.
## Related Documentation

- [Known issues](https://docs.swift.org/latest/documentation/testing/known-issues)

## Recording known issues in tests

- [withKnownIssue(\_:isIntermittent:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:sourcelocation:_:))
- [withKnownIssue(\_:isIntermittent:sourceLocation:\_:when:matching:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:sourcelocation:_:when:matching:))
- [withKnownIssue(\_:isIntermittent:isolation:sourceLocation:\_:when:matching:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:isolation:sourcelocation:_:when:matching:))
- [KnownIssueMatcher](https://docs.swift.org/latest/documentation/testing/knownissuematcher)