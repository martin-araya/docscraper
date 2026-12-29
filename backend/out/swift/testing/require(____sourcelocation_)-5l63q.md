
# require(\_:\_:sourceLocation:)

Check that an expectation has passed after a condition has been evaluated and throw an error if it failed.
```swift
@freestanding(expression) macro require(_ condition: Bool, _ comment: @autoclosure () -> Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation)
```

## Parameters

The condition to be evaluated.
A comment describing the expectation.
The source location to which recorded expectations and issues should be attributed.
## Requirements

- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)
- [Describing and reflecting values](https://docs.swift.org/latest/documentation/testing/describing-values)
- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)

## Overview

An instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) if `condition` evaluates to `false`.
If `condition` evaluates to `false`, an [Issue](https://docs.swift.org/latest/documentation/testing/issue) is recorded for the test that is running in the current task and an instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) is thrown.
## Checking expectations

- [expect(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/expect(_:_:sourcelocation:))
- [require(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/require(_:_:sourcelocation:)-6w9oo)