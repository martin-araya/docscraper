
# init(elements:)

Convert a typed span to a raw span.
```swift
@_lifetime(copy elements) init<Element>(elements: consuming MutableSpan<Element>) where Element : ConvertibleFromBytes, Element : ConvertibleToBytes
```

## Parameters

An existing `MutableSpan<Element>`, from which this `MutableRawSpan` will inherit its lifetime.
## Discussion

Creates a `MutableRawSpan` over the memory represented by a `MutableSpan<Element>`.