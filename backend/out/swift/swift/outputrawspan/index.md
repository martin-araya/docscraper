
# OutputRawSpan

`OutputRawSpan` is a reference to a contiguous region of memory which starts with some number of initialized bytes, followed by uninitialized memory. It provides operations to access the bytes it stores, as well as to append and to remove bytes.
```swift
@frozen struct OutputRawSpan
```

## Conforms To

[Iterable](https://docs.swift.org/latest/documentation/swift/iterable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Safe Memory Access

- [Span](https://docs.swift.org/latest/documentation/swift/span)
- [RawSpan](https://docs.swift.org/latest/documentation/swift/rawspan)
- [OutputSpan](https://docs.swift.org/latest/documentation/swift/outputspan)
- [UTF8Span](https://docs.swift.org/latest/documentation/swift/utf8span)
- [MutableSpan](https://docs.swift.org/latest/documentation/swift/mutablespan)
- [MutableRawSpan](https://docs.swift.org/latest/documentation/swift/mutablerawspan)