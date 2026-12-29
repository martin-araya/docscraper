
# Issue.Kind.confirmationMiscounted(actual:expected:)

An issue due to a confirmation being confirmed the wrong number of times.
```swift
indirect case confirmationMiscounted(actual: Int, expected: any RangeExpression & Sendable)
```

## Parameters

The number of times [confirm(count:)](https://docs.swift.org/latest/documentation/testing/confirmation/confirm(count:)) was actually called.
The expected number of times [confirm(count:)](https://docs.swift.org/latest/documentation/testing/confirmation/confirm(count:)) should have been called.
## Discussion

This issue can occur when calling [confirmation(\_:expectedCount:isolation:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/confirmation(_:expectedcount:isolation:sourcelocation:_:)-5mqz2) or [confirmation(\_:expectedCount:isolation:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/confirmation(_:expectedcount:isolation:sourcelocation:_:)-l3il) when the confirmation passed to these functions’ `body` closures is confirmed too few or too many times.