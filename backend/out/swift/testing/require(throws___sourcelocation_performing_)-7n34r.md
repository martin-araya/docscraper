
# require(throws:\_:sourceLocation:performing:)

Check that an expression always throws an error of a given type, and throw an error if it does not.
```swift
@discardableResult @freestanding(expression) macro require<E, R>(throws errorType: E.Type, _ comment: @autoclosure () -> Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation, performing expression: () async throws -> R) -> E where E : Error
```

## Parameters

The type of error that is expected to be thrown. If `expression` could throw *any* error, or the specific type of thrown error is unimportant, pass `` (any Error).self ``.
A comment describing the expectation.
The source location to which recorded expectations and issues should be attributed.
The expression to be evaluated.
## Return Value

The instance of `errorType` that was thrown by `expression`.
## Requirements

- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)

## Overview

An instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) if `expression` does not throw a matching error. The error thrown by `expression` is not rethrown.
Use this overload of `#require()` when the expression `expression` *should* throw an error of a given type:
```swift
try #require(throws: EngineFailureError.self) {
  FoodTruck.shared.engine.batteryLevel = 0
  try FoodTruck.shared.engine.start()
}
```

If `expression` does not throw an error, or if it throws an error that is not an instance of `errorType`, an [Issue](https://docs.swift.org/latest/documentation/testing/issue) is recorded for the test that is running in the current task and an instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) is thrown. Any value returned by `expression` is discarded.
If you use this macro with a Swift compiler version lower than 6.1, it doesn’t return a value.
If the thrown error need only equal another instance of [Error](https://developer.apple.com/documentation/swift/error), use [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-4djuw) instead.
If `expression` should *never* throw, simply invoke the code without using this macro. The test will then fail if an error is thrown.
## Checking that errors are thrown

- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)
- [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-1hfms)
- [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-7du1h)
- [expect(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/expect(_:sourcelocation:performing:throws:))
- [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-4djuw)
- [require(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/require(_:sourcelocation:performing:throws:))