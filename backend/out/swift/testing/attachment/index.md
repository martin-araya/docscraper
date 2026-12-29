
# Attachment

A type describing values that can be attached to the output of a test run and inspected later by the user.
```swift
struct Attachment<AttachableValue> where AttachableValue : Attachable, AttachableValue : ~Copyable
```

## Requirements

- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)

## Overview

To create an attachment, you need a value of some type that conforms to [Attachable](https://docs.swift.org/latest/documentation/testing/attachable). Initialize an instance of [Attachment](https://docs.swift.org/latest/documentation/testing/attachment) with that value and, optionally, a preferred filename to use when saving the attachment. To record the attachment, call [record(\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/attachment/record(_:sourcelocation:)). Alternatively, pass your attachable value directly to [record(\_:named:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/attachment/record(_:named:sourcelocation:)).
## Attaching values to tests

- [Attachable](https://docs.swift.org/latest/documentation/testing/attachable)
- [AttachableWrapper](https://docs.swift.org/latest/documentation/testing/attachablewrapper)