
# Test(\_:\_:arguments:)

Declare a test parameterized over a collection of values.
```swift
@attached(peer) macro Test<C>(_ displayName: String? = nil, _ traits: any TestTrait..., arguments collection: C) where C : Collection, C : Sendable, C.Element : Sendable
```

## Parameters

The customized display name of this test. If the value of this argument is `nil`, the display name of the test is derived from the associated function’s name.
Zero or more traits to apply to this test.
A collection of values to pass to the associated test function.
## Overview

You can prefix the expression you pass to `collection` with `try` or `await`. The testing library evaluates the expression lazily only if it determines that the associated test will run. During testing, the testing library calls the associated test function once for each element in `collection`.
## Related Documentation

- [Defining test functions](https://docs.swift.org/latest/documentation/testing/definingtests)

## Test parameterization

- [Implementing parameterized tests](https://docs.swift.org/latest/documentation/testing/parameterizedtesting)
- [Test(\_:\_:arguments:\_:)](https://docs.swift.org/latest/documentation/testing/test(_:_:arguments:_:))
- [Test(\_:\_:arguments:)](https://docs.swift.org/latest/documentation/testing/test(_:_:arguments:)-3rzok)
- [CustomTestArgumentEncodable](https://docs.swift.org/latest/documentation/testing/customtestargumentencodable)
- [Test.Case](https://docs.swift.org/latest/documentation/testing/test/case)