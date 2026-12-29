
# Span

`Span<Element>` represents a contiguous region of memory which contains initialized instances of `Element`.
```swift
@frozen struct Span<Element> where Element : ~Copyable
```

## Overview

A `Span` instance is a non-owning, non-escaping view into memory. When a `Span` is created, it inherits the lifetime of the container owning the contiguous memory, ensuring temporal safety and avoiding use-after-free errors. Operations on `Span` are bounds-checked, ensuring spatial safety and avoiding buffer overflow errors.
## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable) · [Iterable](https://docs.swift.org/latest/documentation/swift/iterable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Safe Memory Access

- [RawSpan](https://docs.swift.org/latest/documentation/swift/rawspan)
- [OutputSpan](https://docs.swift.org/latest/documentation/swift/outputspan)
- [OutputRawSpan](https://docs.swift.org/latest/documentation/swift/outputrawspan)
- [UTF8Span](https://docs.swift.org/latest/documentation/swift/utf8span)
- [MutableSpan](https://docs.swift.org/latest/documentation/swift/mutablespan)
- [MutableRawSpan](https://docs.swift.org/latest/documentation/swift/mutablerawspan)