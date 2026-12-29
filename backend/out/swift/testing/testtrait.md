
# TestTrait

A protocol describing a trait that you can add to a test function.
```swift
protocol TestTrait : Trait
```

## Overview

The testing library defines a number of traits that you can add to test functions. You can also define your own traits by creating types that conform to this protocol, or to the [SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait) protocol.
## Inherits From

[Trait](https://docs.swift.org/latest/documentation/testing/trait)
## Conforming Types

[Bug](https://docs.swift.org/latest/documentation/testing/bug) · [Comment](https://docs.swift.org/latest/documentation/testing/comment) · [ConditionTrait](https://docs.swift.org/latest/documentation/testing/conditiontrait) · [IssueHandlingTrait](https://docs.swift.org/latest/documentation/testing/issuehandlingtrait) · [ParallelizationTrait](https://docs.swift.org/latest/documentation/testing/parallelizationtrait) · [Tag.List](https://docs.swift.org/latest/documentation/testing/tag/list) · [TimeLimitTrait](https://docs.swift.org/latest/documentation/testing/timelimittrait)
## Creating custom traits

- [Trait](https://docs.swift.org/latest/documentation/testing/trait)
- [SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait)
- [TestScoping](https://docs.swift.org/latest/documentation/testing/testscoping)