
# disabled(\_:sourceLocation:)

Constructs a condition trait that disables a test unconditionally.
```swift
static func disabled(_ comment: Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation) -> Self
```

## Parameters

An optional comment that describes this trait.
The source location of the trait.
## Return Value

An instance of [ConditionTrait](https://docs.swift.org/latest/documentation/testing/conditiontrait) that always disables the test to which it is added.