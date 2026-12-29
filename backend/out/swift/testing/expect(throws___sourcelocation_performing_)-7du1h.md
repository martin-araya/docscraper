
# expect(throws:\_:sourceLocation:performing:)

Check that an expression always throws a specific error.
```swift
@discardableResult @freestanding(expression) macro expect<E, R>(throws error: E, _ comment: @autoclosure () -> Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation, performing expression: () async throws -> R) -> E? where E : Equatable, E : Error
```

## Parameters

The error that is expected to be thrown.
A comment describing the expectation.
The source location to which recorded expectations and issues should be attributed.
The expression to be evaluated.
## Return Value

If the expectation passes, the instance of `E` that was thrown by `expression` and is equal to `error`. If the expectation fails, the result is `nil`.
## Requirements

- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)

## Overview

Use this overload of `#expect()` when the expression `expression` *should* throw a specific error:
```swift
#expect(throws: EngineFailureError.batteryDied) {
  FoodTruck.shared.engine.batteryLevel = 0
  try FoodTruck.shared.engine.start()
}
```

If `expression` does not throw an error, or if it throws an error that is not equal to `error`, an [Issue](https://docs.swift.org/latest/documentation/testing/issue) is recorded for the test that is running in the current task. Any value returned by `expression` is discarded.
If you use this macro with a Swift compiler version lower than 6.1, it doesn’t return a value.
If the thrown error need only be an instance of a particular type, use [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-1hfms) instead.
## Checking that errors are thrown

- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)
- [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-1hfms)
- [expect(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/expect(_:sourcelocation:performing:throws:))
- [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-7n34r)
- [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-4djuw)
- [require(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/require(_:sourcelocation:performing:throws:))