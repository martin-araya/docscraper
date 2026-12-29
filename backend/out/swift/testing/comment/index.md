
# Comment

A type that represents a comment related to a test.
```swift
struct Comment
```

## Overview

Use this type to provide context or background information about a test’s purpose, explain how a complex test operates, or include details which may be helpful when diagnosing issues recorded by a test.
To add a comment to a test or suite, add a code comment before its `@Test` or `@Suite` attribute. See [Adding comments to tests](https://docs.swift.org/latest/documentation/testing/addingcomments) for more details.
To reference bugs related to a test, use [bug(\_:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:_:)), [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-10yf5), or [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-3vtpl).
## Conforms To

[SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait) · [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait) · [Trait](https://docs.swift.org/latest/documentation/testing/trait)
## Supporting types

- [Bug](https://docs.swift.org/latest/documentation/testing/bug)
- [ConditionTrait](https://docs.swift.org/latest/documentation/testing/conditiontrait)
- [IssueHandlingTrait](https://docs.swift.org/latest/documentation/testing/issuehandlingtrait)
- [ParallelizationTrait](https://docs.swift.org/latest/documentation/testing/parallelizationtrait)
- [Tag](https://docs.swift.org/latest/documentation/testing/tag)
- [Tag.List](https://docs.swift.org/latest/documentation/testing/tag/list)
- [TimeLimitTrait](https://docs.swift.org/latest/documentation/testing/timelimittrait)