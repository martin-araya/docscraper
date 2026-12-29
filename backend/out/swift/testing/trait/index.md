
# Trait

A protocol describing traits that can be added to a test function or to a test suite.
```swift
protocol Trait : Sendable
```

## Overview

The testing library defines a number of traits that can be added to test functions and to test suites. Define your own traits by creating types that conform to [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait) or [SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait):
[TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait)
[SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait)
You can add a trait that conforms to both [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait) and [SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait) to test functions and test suites.
## Inherited By

[SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait) · [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait)
## Conforming Types

[Bug](https://docs.swift.org/latest/documentation/testing/bug) · [Comment](https://docs.swift.org/latest/documentation/testing/comment) · [ConditionTrait](https://docs.swift.org/latest/documentation/testing/conditiontrait) · [IssueHandlingTrait](https://docs.swift.org/latest/documentation/testing/issuehandlingtrait) · [ParallelizationTrait](https://docs.swift.org/latest/documentation/testing/parallelizationtrait) · [Tag.List](https://docs.swift.org/latest/documentation/testing/tag/list) · [TimeLimitTrait](https://docs.swift.org/latest/documentation/testing/timelimittrait)
## Creating custom traits

- [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait)
- [SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait)
- [TestScoping](https://docs.swift.org/latest/documentation/testing/testscoping)