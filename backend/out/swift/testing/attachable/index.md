
# Attachable

A protocol describing a type whose instances can be recorded and saved as part of a test run.
```swift
protocol Attachable : ~Copyable
```

## Requirements

- [Migrating a test from XCTest](https://docs.swift.org/latest/documentation/testing/migratingfromxctest)

## Overview

To attach an attachable value to a test, pass it to [record(\_:named:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/attachment/record(_:named:sourcelocation:)). To further configure an attachable value before you attach it, use it to initialize an instance of [Attachment](https://docs.swift.org/latest/documentation/testing/attachment) and set its properties before passing it to [record(\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/attachment/record(_:sourcelocation:)).
The testing library provides default conformances to this protocol for a variety of standard library types. Most user-defined types do not need to conform to this protocol.
A type should conform to this protocol if it can be represented as a sequence of bytes that would be diagnostically useful if a test fails. If a type cannot conform directly to this protocol (such as a non-final class or a type declared in a third-party module), you can create a wrapper type that conforms to [AttachableWrapper](https://docs.swift.org/latest/documentation/testing/attachablewrapper) to act as a proxy.
## Inherited By

[AttachableWrapper](https://docs.swift.org/latest/documentation/testing/attachablewrapper)
## Conforming Types

[Array](https://docs.swift.org/latest/documentation/testing/swift/array) · [ArraySlice](https://docs.swift.org/latest/documentation/testing/swift/arrayslice) · [ContiguousArray](https://docs.swift.org/latest/documentation/testing/swift/contiguousarray) · [String](https://docs.swift.org/latest/documentation/testing/swift/string) · [Substring](https://docs.swift.org/latest/documentation/testing/swift/substring)
## Attaching values to tests

- [Attachment](https://docs.swift.org/latest/documentation/testing/attachment)
- [AttachableWrapper](https://docs.swift.org/latest/documentation/testing/attachablewrapper)