
# TestScoping

A protocol that tells the test runner to run custom code before or after it runs a test suite or test function.
```swift
protocol TestScoping : Sendable
```

## Overview

Provide custom scope for tests by implementing the [scopeProvider(for:testCase:)](https://docs.swift.org/latest/documentation/testing/trait/scopeprovider(for:testcase:)) method, returning a type that conforms to this protocol. Create a custom scope to consolidate common set-up and tear-down logic for tests which have similar needs, which allows each test function to focus on the unique aspects of its test.
## Conforming Types

[IssueHandlingTrait](https://docs.swift.org/latest/documentation/testing/issuehandlingtrait) · [Never](https://docs.swift.org/latest/documentation/testing/swift/never) · [ParallelizationTrait](https://docs.swift.org/latest/documentation/testing/parallelizationtrait)
## Creating custom traits

- [Trait](https://docs.swift.org/latest/documentation/testing/trait)
- [TestTrait](https://docs.swift.org/latest/documentation/testing/testtrait)
- [SuiteTrait](https://docs.swift.org/latest/documentation/testing/suitetrait)