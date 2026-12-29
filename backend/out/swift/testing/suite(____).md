
# Suite(\_:\_:)

Declare a test suite.
```swift
@attached(peer) macro Suite(_ displayName: String? = nil, _ traits: any SuiteTrait...)
```

## Parameters

The customized display name of this test suite. If the value of this argument is `nil`, the display name of the test is derived from the associated type’s name.
Zero or more traits to apply to this test suite.
## Overview

A test suite is a type that contains one or more test functions. Any type may be a test suite.
The use of the `@Suite` attribute is optional; types are recognized as test suites even if they do not have the `@Suite` attribute applied to them.
When adding test functions to a type extension, do not use the `@Suite` attribute. Only a type’s primary declaration may have the `@Suite` attribute applied to it.
## Related Documentation

- [Organizing test functions with suite types](https://docs.swift.org/latest/documentation/testing/organizingtests)

## Essentials

- [Defining test functions](https://docs.swift.org/latest/documentation/testing/definingtests)
- [Organizing test functions with suite types](https://docs.swift.org/latest/documentation/testing/organizingtests)
- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)
- [Test(\_:\_:)](https://docs.swift.org/latest/documentation/testing/test(_:_:))
- [Test](https://docs.swift.org/latest/documentation/testing/test)