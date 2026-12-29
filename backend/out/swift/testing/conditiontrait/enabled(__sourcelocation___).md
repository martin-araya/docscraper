
# enabled(\_:sourceLocation:\_:)

Constructs a condition trait that disables a test if it returns `false`.
```swift
static func enabled(_ comment: Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation, _ condition: @escaping @Sendable () async throws -> Bool) -> Self
```

## Parameters

An optional comment that describes this trait.
The source location of the trait.
A closure that contains the trait’s custom condition logic. If this closure returns `true`, the trait allows the test to run. Otherwise, the testing library skips the test.
## Return Value

An instance of [ConditionTrait](https://docs.swift.org/latest/documentation/testing/conditiontrait) that evaluates the closure you provide.