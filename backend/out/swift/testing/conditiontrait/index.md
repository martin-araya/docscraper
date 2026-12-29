
# ConditionTrait

A type that defines a condition which must be satisfied for the testing library to enable a test.
```swift
struct ConditionTrait
```

## Requirements

- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)

## Overview

To add this trait to a test, use one of the following functions:
- [enabled(if:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/trait/enabled(if:_:sourcelocation:))
- [enabled(\_:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/trait/enabled(_:sourcelocation:_:))
- [disabled(\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/trait/disabled(_:sourcelocation:))
- [disabled(if:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/trait/disabled(if:_:sourcelocation:))
- [disabled(\_:sourceLocation:\_:)](https://docs.swift.org/latest/documentation/testing/trait/disabled(_:sourcelocation:_:))

## Conforms To

[SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait) · [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait) · [Trait](https://docs.swift.org/latest/documentation/testing/trait)
## Supporting types

- [Bug](https://docs.swift.org/latest/documentation/testing/bug)
- [Comment](https://docs.swift.org/latest/documentation/testing/comment)
- [IssueHandlingTrait](https://docs.swift.org/latest/documentation/testing/issuehandlingtrait)
- [ParallelizationTrait](https://docs.swift.org/latest/documentation/testing/parallelizationtrait)
- [Tag](https://docs.swift.org/latest/documentation/testing/tag)
- [Tag.List](https://docs.swift.org/latest/documentation/testing/tag/list)
- [TimeLimitTrait](https://docs.swift.org/latest/documentation/testing/timelimittrait)