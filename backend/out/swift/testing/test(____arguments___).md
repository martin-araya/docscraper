
# Test(\_:\_:arguments:\_:)

Declare a test parameterized over two collections of values.
```swift
@attached(peer) macro Test<C1, C2>(_ displayName: String? = nil, _ traits: any TestTrait..., arguments collection1: C1, _ collection2: C2) where C1 : Collection, C1 : Sendable, C2 : Collection, C2 : Sendable, C1.Element : Sendable, C2.Element : Sendable
```

## Parameters

The customized display name of this test. If the value of this argument is `nil`, the display name of the test is derived from the associated function’s name.
Zero or more traits to apply to this test.
A collection of values to pass to `testFunction`.
A second collection of values to pass to `testFunction`.
## Overview

You can prefix the expressions you pass to `collection1` or `collection2` with `try` or `await`. The testing library evaluates the expressions lazily only if it determines that the associated test will run. During testing, the testing library calls the associated test function once for each pair of elements in `collection1` and `collection2`.
## Related Documentation

- [Defining test functions](https://docs.swift.org/latest/documentation/testing/definingtests)

## Test parameterization

- [Implementing parameterized tests](https://docs.swift.org/latest/documentation/testing/parameterizedtesting)
- [Test(\_:\_:arguments:)](https://docs.swift.org/latest/documentation/testing/test(_:_:arguments:)-8kn7a)
- [Test(\_:\_:arguments:)](https://docs.swift.org/latest/documentation/testing/test(_:_:arguments:)-3rzok)
- [CustomTestArgumentEncodable](https://docs.swift.org/latest/documentation/testing/customtestargumentencodable)
- [Test.Case](https://docs.swift.org/latest/documentation/testing/test/case)