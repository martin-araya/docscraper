
# AttachableWrapper

A protocol describing a type whose instances can be recorded and saved as part of a test run and which contains another value that it stands in for.
```swift
protocol AttachableWrapper<Wrapped> : Attachable, ~Copyable
```

## Overview

To attach an attachable value to a test, pass it to [record(\_:named:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/attachment/record(_:named:sourcelocation:)). To further configure an attachable value before you attach it, use it to initialize an instance of [Attachment](https://docs.swift.org/latest/documentation/testing/attachment) and set its properties before passing it to [record(\_:sourceLocation:)](https://docs.swift.org/latest/documentation/testing/attachment/record(_:sourcelocation:)). An attachable value can only be attached to a test once.
A type can conform to this protocol if it represents another type that cannot directly conform to [Attachable](https://docs.swift.org/latest/documentation/testing/attachable), such as a non-final class or a type declared in a third-party module.
## Inherits From

[Attachable](https://docs.swift.org/latest/documentation/testing/attachable)
## Attaching values to tests

- [Attachment](https://docs.swift.org/latest/documentation/testing/attachment)
- [Attachable](https://docs.swift.org/latest/documentation/testing/attachable)