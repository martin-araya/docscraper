
# expect(throws:\_:sourceLocation:performing:)

Check that an expression always throws an error of a given type.
```swift
@discardableResult @freestanding(expression) macro expect<E, R>(throws errorType: E.Type, _ comment: @autoclosure () -> Comment? = nil, sourceLocation: SourceLocation = #_sourceLocation, performing expression: () async throws -> R) -> E? where E : Error
```

## Parameters

The type of error that is expected to be thrown. If `expression` could throw *any* error, or the specific type of thrown error is unimportant, pass `` (any Error).self ``.
A comment describing the expectation.
The source location to which recorded expectations and issues should be attributed.
The expression to be evaluated.
## Return Value

If the expectation passes, the instance of `errorType` that was thrown by `expression`. If the expectation fails, the result is `nil`.
## Requirements

- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)

## Overview

Use this overload of `#expect()` when the expression `expression` *should* throw an error of a given type:
```swift
#expect(throws: EngineFailureError.self) {
  FoodTruck.shared.engine.batteryLevel = 0
  try FoodTruck.shared.engine.start()
}
```

If `expression` does not throw an error, or if it throws an error that is not an instance of `errorType`, an [Issue](https://docs.swift.org/latest/documentation/testing/issue) is recorded for the test that is running in the current task. Any value returned by `expression` is discarded.
If you use this macro with a Swift compiler version lower than 6.1, it doesn’t return a value.
If the thrown error need only equal another instance of [Error](https://developer.apple.com/documentation/swift/error), use [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-7du1h) instead.
## Expressions that should never throw

If the expression `expression` should *never* throw any error, you can pass [Never.self](https://developer.apple.com/documentation/swift/never):
```swift
#expect(throws: Never.self) {
  FoodTruck.shared.engine.batteryLevel = 100
  try FoodTruck.shared.engine.start()
}
```

If `expression` throws an error, an [Issue](https://docs.swift.org/latest/documentation/testing/issue) is recorded for the test that is running in the current task. Any value returned by `expression` is discarded.
Test functions can be annotated with `throws` and can throw errors which are then recorded as issues when the test runs. If the intent is for a test to fail when an error is thrown by `expression`, rather than to explicitly check that an error is *not* thrown by it, do not use this macro. Instead, simply call the code in question and allow it to throw an error naturally.
## Checking that errors are thrown

- [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code)
- [expect(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/expect(throws:_:sourcelocation:performing:)-7du1h)
- [expect(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/expect(_:sourcelocation:performing:throws:))
- [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-7n34r)
- [require(throws:\_:sourceLocation:performing:)](https://docs.swift.org/latest/documentation/testing/require(throws:_:sourcelocation:performing:)-4djuw)
- [require(\_:sourceLocation:performing:throws:)](https://docs.swift.org/latest/documentation/testing/require(_:sourcelocation:performing:throws:))