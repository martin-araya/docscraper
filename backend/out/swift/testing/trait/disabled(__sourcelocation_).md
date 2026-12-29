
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
## Requirements

- [Enabling and disabling tests](https://docs.swift.org/latest/documentation/testing/enablinganddisabling)
- [Organizing test functions with suite types](https://docs.swift.org/latest/documentation/testing/organizingtests)

## Customizing runtime behaviors

- [Enabling and disabling tests](https://docs.swift.org/latest/documentation/testing/enablinganddisabling)
- [Limiting the running time of tests](https://docs.swift.org/latest/documentation/testing/limitingexecutiontime)
- [enabled(if:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/trait/enabled(if:_:sourcelocation:))
- [enabled(\_:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/trait/enabled(_:sourcelocation:_:))
- [disabled(if:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/trait/disabled(if:_:sourcelocation:))
- [disabled(\_:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/trait/disabled(_:sourcelocation:_:))
- [timeLimit(\_:)](https://docs.swift.org/latest/documentation/testing/trait/timelimit(_:))