
# MutableSpan

`MutableSpan<Element>` represents a contiguous region of memory which contains initialized instances of `Element`.
```swift
@frozen struct MutableSpan<Element> where Element : ~Copyable
```

## Conforms To

[Iterable](https://docs.swift.org/latest/documentation/swift/iterable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Safe Memory Access

- [Span](https://docs.swift.org/latest/documentation/swift/span)
- [RawSpan](https://docs.swift.org/latest/documentation/swift/rawspan)
- [OutputSpan](https://docs.swift.org/latest/documentation/swift/outputspan)
- [OutputRawSpan](https://docs.swift.org/latest/documentation/swift/outputrawspan)
- [UTF8Span](https://docs.swift.org/latest/documentation/swift/utf8span)
- [MutableRawSpan](https://docs.swift.org/latest/documentation/swift/mutablerawspan)