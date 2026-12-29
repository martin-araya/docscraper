
# init(elements:)

View a typed span as a raw span.
```swift
@_lifetime(copy span) init<Element>(elements span: Span<Element>) where Element : ConvertibleToBytes
```

## Parameters

An existing `Span<Element>`, from which this `RawSpan` will inherit its lifetime.
## Discussion

Creates a `RawSpan` over the memory represented by a `Span<Element>`.