
# Test

A type representing a test or suite.
```swift
struct Test
```

## Overview

An instance of this type may represent:
- A type containing zero or more tests (i.e. a *test suite*);
- An individual test function (possibly contained within a type); or
- A test function parameterized over one or more sequences of inputs.

Two instances of this type are considered to be equal if the values of their [id](https://docs.swift.org/latest/documentation/testing/test/id-swift.property) properties are equal.
## Essentials

- [Defining test functions](https://docs.swift.org/latest/documentation/testing/definingtests)
- [Organizing test functions with suite types](https://docs.swift.org/latest/documentation/testing/organizingtests)
- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)
- [Test(\_:\_:)](https://docs.swift.org/latest/documentation/testing/test(_:_:))
- [Suite(\_:\_:)](https://docs.swift.org/latest/documentation/testing/suite(_:_:))