
# OutputSpan

`OutputSpan` is a reference to a contiguous region of memory that starts with some number of initialized `Element` instances followed by uninitialized memory. It provides operations to access the items it stores, as well as to add new elements and to remove existing ones.
```swift
@frozen struct OutputSpan<Element> where Element : ~Copyable
```

## Conforms To

[Iterable](https://docs.swift.org/latest/documentation/swift/iterable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Safe Memory Access

- [Span](https://docs.swift.org/latest/documentation/swift/span)
- [RawSpan](https://docs.swift.org/latest/documentation/swift/rawspan)
- [OutputRawSpan](https://docs.swift.org/latest/documentation/swift/outputrawspan)
- [UTF8Span](https://docs.swift.org/latest/documentation/swift/utf8span)
- [MutableSpan](https://docs.swift.org/latest/documentation/swift/mutablespan)
- [MutableRawSpan](https://docs.swift.org/latest/documentation/swift/mutablerawspan)