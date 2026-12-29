
# SuiteTrait

A protocol describing a trait that you can add to a test suite.
```swift
protocol SuiteTrait : Trait
```

## Overview

The testing library defines a number of traits that you can add to test suites. You can also define your own traits by creating types that conform to this protocol, or to the [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait) protocol.
## Inherits From

[Trait](https://docs.swift.org/latest/documentation/testing/trait)
## Conforming Types

[Bug](https://docs.swift.org/latest/documentation/testing/bug) · [Comment](https://docs.swift.org/latest/documentation/testing/comment) · [ConditionTrait](https://docs.swift.org/latest/documentation/testing/conditiontrait) · [IssueHandlingTrait](https://docs.swift.org/latest/documentation/testing/issuehandlingtrait) · [ParallelizationTrait](https://docs.swift.org/latest/documentation/testing/parallelizationtrait) · [Tag.List](https://docs.swift.org/latest/documentation/testing/tag/list) · [TimeLimitTrait](https://docs.swift.org/latest/documentation/testing/timelimittrait)
## Creating custom traits

- [Trait](https://docs.swift.org/latest/documentation/testing/trait)
- [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait)
- [TestScoping](https://docs.swift.org/latest/documentation/testing/testscoping)