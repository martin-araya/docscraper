
# isFailure

Whether or not this issue should cause the test it’s associated with to be considered a failure.
```swift
var isFailure: Bool { get }
```

## Discussion

The value of this property is `true` for issues which have a severity level of [Issue.Severity.error](https://docs.swift.org/latest/documentation/testing/issue/severity-swift.enum/error) or greater and are not known issues via [withKnownIssue(\_:isIntermittent:sourceLocation:\_:when:matching:)](https://docs.swift.org/latest/documentation/testing/withknownissue(_:isintermittent:sourcelocation:_:when:matching:)). Otherwise, the value of this property is `false.`
Use this property to determine if an issue should be considered a failure, instead of directly comparing the value of the [severity](https://docs.swift.org/latest/documentation/testing/issue/severity-swift.property) property.