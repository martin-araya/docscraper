
# Test(\_:\_:)

Declare a test.
```swift
@attached(peer) macro Test(_ displayName: String? = nil, _ traits: any TestTrait...)
```

## Parameters

The customized display name of this test. If the value of this argument is `nil`, the display name of the test is derived from the associated function’s name.
Zero or more traits to apply to this test.
## Related Documentation

- [Defining test functions](https://docs.swift.org/latest/documentation/testing/definingtests)

## Essentials

- [Defining test functions](https://docs.swift.org/latest/documentation/testing/definingtests)
- [Organizing test functions with suite types](https://docs.swift.org/latest/documentation/testing/organizingtests)
- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)
- [Test](https://docs.swift.org/latest/documentation/testing/test)
- [Suite(\_:\_:)](https://docs.swift.org/latest/documentation/testing/suite(_:_:))