
# require(throws:\_:sourceLocation:performing:)

```swift
@discardableResult @freestanding(expression) macro require<E, R>(throws error: E, _ comment: @autoclosure () -> Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation, performing expression: () async throws -> R) -> E where E : Equatable, E : Error
```

## Return Value

The instance of `E` that was thrown by `expression` and is equal to `error`.
## Overview

An instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) if `expression` does not throw a matching error. The error thrown by `expression` is not rethrown.
Use this overload of `#require()` when the expression `expression` *should* throw a specific error:
```swift
try #require(throws: EngineFailureError.batteryDied) {
  FoodTruck.shared.engine.batteryLevel = 0
  try FoodTruck.shared.engine.start()
}
```

If `expression` does not throw an error, or if it throws an error that is not equal to `error`, an [Issue](https://docs.swift.org/latest/documentation/testing/issue) is recorded for the test that is running in the current task and an instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) is thrown. Any value returned by `expression` is discarded.
If you use this macro with a Swift compiler version lower than 6.1, it doesn’t return a value.
If the thrown error need only be an instance of a particular type, use [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-7n34r) instead.
## Checking that errors are thrown

- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)
- [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-1hfms)
- [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-7du1h)
- [expect(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/expect(_:sourcelocation:performing:throws:))
- [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-7n34r)
- [require(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/require(_:sourcelocation:performing:throws:))