
# require(\_:\_:sourceLocation:)

Unwrap an optional value or, if it is `nil`, fail and throw an error.
```swift
@freestanding(expression) macro require<T>(_ optionalValue: T?, _ comment: @autoclosure () -> Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation) -> T
```

## Parameters

The optional value to be unwrapped.
A comment describing the expectation.
The source location to which recorded expectations and issues should be attributed.
## Return Value

The unwrapped value of `optionalValue`.
## Requirements

- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)

## Overview

An instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) if `optionalValue` is `nil`.
If `optionalValue` is `nil`, an [Issue](https://docs.swift.org/latest/documentation/testing/issue) is recorded for the test that is running in the current task and an instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) is thrown.
## Checking expectations

- [expect(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/expect(_:_:sourcelocation:))
- [require(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/require(_:_:sourcelocation:)-5l63q)