
# Expectations and confirmations

Check for expected values, outcomes, and asynchronous events in tests.
## Overview

Use [expect(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/expect(_:_:sourcelocation:)) and [require(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/require(_:_:sourcelocation:)-5l63q) macros to validate expected outcomes. To validate that an error is thrown, or *not* thrown, the testing library provides several overloads of the macros that you can use. For more information, see [Testing for errors in Swift code](https://docs.swift.org/latest/documentation/testing/testing-for-errors-in-swift-code).
Use a [Confirmation](https://docs.swift.org/latest/documentation/testing/confirmation) to confirm the occurrence of an asynchronous event that you can’t check directly using an expectation. For more information, see [Testing asynchronous code](https://docs.swift.org/latest/documentation/testing/testing-asynchronous-code).
### Validate your code’s result

To validate that your code produces an expected value, use [expect(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/expect(_:_:sourcelocation:)). This macro captures the expression you pass, and provides detailed information when the code doesn’t satisfy the expectation.
```swift
@Test func calculatingOrderTotal() {
  let calculator = OrderCalculator()
  #expect(calculator.total(of: [3, 3]) == 7)
  // Prints "Expectation failed: calculator.total(of: [3, 3]) == 7"
}
```

Your test keeps running after [expect(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/expect(_:_:sourcelocation:)) fails. To stop the test when the code doesn’t satisfy a requirement, use [require(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/require(_:_:sourcelocation:)-5l63q) instead:
```swift
@Test func returningCustomerRemembersUsualOrder() throws {
  let customer = try #require(Customer(id: 123))
  // The test runner doesn't reach this line if the customer is nil.
  #expect(customer.usualOrder.countOfItems == 2)
}
```

[require(\_:\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/require(_:_:sourcelocation:)-5l63q) throws an instance of [ExpectationFailedError](https://docs.swift.org/latest/documentation/testing/expectationfailederror) when your code fails to satisfy the requirement.
## Behavior validation

- [Known issues](https://docs.swift.org/latest/documentation/testing/known-issues)