
# require(processExitsWith:observing:\_:sourceLocation:performing:)

Check that an expression causes the process to terminate in a given fashion and throw an error if it did not.
```swift
@discardableResult @freestanding(expression) macro require(processExitsWith expectedExitCondition: ExitTest.Condition, observing observedValues: [any PartialKeyPath<ExitTest.Result> & Sendable] = [], _ comment: @autoclosure () -> Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation, performing expression: @escaping @Sendable () async throws -> Void) -> ExitTest.Result
```

## Parameters

The expected exit condition.
An array of key paths representing results from within the exit test that should be observed and returned by this macro. The [exitStatus](https://docs.swift.org/latest/documentation/testing/exittest/result/exitstatus) property is always returned.
A comment describing the expectation.
The source location to which recorded expectations and issues should be attributed.
The expression to be evaluated.
## Return Value

An instance of [ExitTest.Result](https://docs.swift.org/latest/documentation/testing/exittest/result) describing the state of the exit test when it exited.
## Requirements

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)

## Overview

An instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) if the exit condition of the child process does not equal `expectedExitCondition`.
Use this overload of `#require()` when an expression will cause the current process to terminate and the nature of that termination will determine if the test passes or fails. For example, to test that calling `fatalError()` causes a process to terminate:
```swift
try await #require(processExitsWith: .failure) {
  fatalError()
}
```

## Checking how processes exit

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)
- [expect(processExitsWith:observing:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(processexitswith:observing:_:sourcelocation:performing:))
- [ExitStatus](https://docs.swift.org/latest/documentation/testing/exitstatus)
- [ExitTest](https://docs.swift.org/latest/documentation/testing/exittest)