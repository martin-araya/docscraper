
# init(unsafeElements:)

Unsafely view a typed span as a raw span.
```swift
@_lifetime(copy span) init<Element>(unsafeElements span: Span<Element>)
```

## Parameters

An existing `Span<Element>`, from which this `RawSpan` will inherit its lifetime.
## Discussion

Creates a `RawSpan` over the memory represented by a `Span<Element>`