
# init(viewing:)

View initialized raw memory as a span of bytes.
```swift
@_lifetime(copy bytes) init(viewing bytes: RawSpan)
```

## Parameters

An existing `RawSpan`, which will define both this `Span`’s lifetime and the memory it represents.