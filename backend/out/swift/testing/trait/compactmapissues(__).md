
# compactMapIssues(\_:)

Constructs an trait that transforms issues recorded by a test.
```swift
static func compactMapIssues(_ transform: @escaping @Sendable (Issue) -> Issue?) -> Self
```

## Parameters

A closure called for each issue recorded by the test this trait is applied to. It is passed a recorded issue, and returns an optional issue to replace the passed-in one.
## Return Value

An instance of [IssueHandlingTrait](https://docs.swift.org/latest/documentation/testing/issuehandlingtrait) that transforms issues.
## Discussion

The `transform` closure is called synchronously each time an issue is recorded by the test this trait is applied to. The closure is passed the recorded issue, and if it returns a non-`nil` value, that will be recorded instead of the original. Otherwise, if the closure returns `nil`, the issue is suppressed and will not be included in the results.
The `transform` closure may be called more than once if the test records multiple issues. If more than one instance of this trait is applied to a test (including via inheritance from a containing suite), the `transform` closure for each instance will be called in right-to-left, innermost-to- outermost order, unless `nil` is returned, which will skip invoking the remaining traits’ closures.
Within `transform`, you may access the current test or test case (if any) using [current](https://docs.swift.org/latest/documentation/testing/test/current) [current](https://docs.swift.org/latest/documentation/testing/test/case/current), respectively. You may also record new issues, although they will only be handled by issue handling traits which precede this trait or were inherited from a containing suite.
`transform` will never be passed an issue for which the value of [kind](https://docs.swift.org/latest/documentation/testing/issue/kind-swift.property) is [Issue.Kind.system](https://docs.swift.org/latest/documentation/testing/issue/kind-swift.enum/system), and may not return such an issue.
## Handling issues

- [filterIssues(\_:)](https://docs.swift.org/latest/documentation/testing/trait/filterissues(_:))