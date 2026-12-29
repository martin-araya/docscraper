
# CustomTestArgumentEncodable

A protocol for customizing how arguments passed to parameterized tests are encoded, which is used to match against when running specific arguments.
```swift
protocol CustomTestArgumentEncodable : Sendable
```

## Requirements

- [Implementing parameterized tests](https://docs.swift.org/latest/documentation/testing/parameterizedtesting)

## Overview

The testing library checks whether a test argument conforms to this protocol, or any of several other known protocols, when running selected test cases. When a test argument conforms to this protocol, that conformance takes highest priority, and the testing library will then call [encodeTestArgument(to:)](https://docs.swift.org/latest/documentation/testing/customtestargumentencodable/encodetestargument(to:)) on the argument. A type that conforms to this protocol is not required to conform to either `Encodable` or `Decodable`.
See [Implementing parameterized tests](https://docs.swift.org/latest/documentation/testing/parameterizedtesting) for a list of the other supported ways to allow running selected test cases.
## Related Documentation

- [Implementing parameterized tests](https://docs.swift.org/latest/documentation/testing/parameterizedtesting)

## Test parameterization

- [Implementing parameterized tests](https://docs.swift.org/latest/documentation/testing/parameterizedtesting)
- [Test(\_:\_:arguments:)](https://docs.swift.org/latest/documentation/testing/test(_:_:arguments:)-8kn7a)
- [Test(\_:\_:arguments:\_:)](https://docs.swift.org/latest/documentation/testing/test(_:_:arguments:_:))
- [Test(\_:\_:arguments:)](https://docs.swift.org/latest/documentation/testing/test(_:_:arguments:)-3rzok)
- [Test.Case](https://docs.swift.org/latest/documentation/testing/test/case)