
# IssueHandlingTrait

A type that allows transforming or filtering the issues recorded by a test.
```swift
struct IssueHandlingTrait
```

## Overview

Use this type to observe or customize the issue(s) recorded by the test this trait is applied to. You can transform a recorded issue by copying it, modifying one or more of its properties, and returning the copy. You can observe recorded issues by returning them unmodified. Or you can suppress an issue by either filtering it using [filterIssues(\_:)](https://docs.swift.org/latest/documentation/testing/trait/filterissues(_:)) or returning `nil` from the closure passed to [compactMapIssues(\_:)](https://docs.swift.org/latest/documentation/testing/trait/compactmapissues(_:)).
When an instance of this trait is applied to a suite, it is recursively inherited by all child suites and tests.
To add this trait to a test, use one of the following functions:
- [compactMapIssues(\_:)](https://docs.swift.org/latest/documentation/testing/trait/compactmapissues(_:))
- [filterIssues(\_:)](https://docs.swift.org/latest/documentation/testing/trait/filterissues(_:))

## Conforms To

[SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait) · [TestScoping](https://docs.swift.org/latest/documentation/testing/testscoping) · [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait) · [Trait](https://docs.swift.org/latest/documentation/testing/trait)
## Supporting types

- [Bug](https://docs.swift.org/latest/documentation/testing/bug)
- [Comment](https://docs.swift.org/latest/documentation/testing/comment)
- [ConditionTrait](https://docs.swift.org/latest/documentation/testing/conditiontrait)
- [ParallelizationTrait](https://docs.swift.org/latest/documentation/testing/parallelizationtrait)
- [Tag](https://docs.swift.org/latest/documentation/testing/tag)
- [Tag.List](https://docs.swift.org/latest/documentation/testing/tag/list)
- [TimeLimitTrait](https://docs.swift.org/latest/documentation/testing/timelimittrait)