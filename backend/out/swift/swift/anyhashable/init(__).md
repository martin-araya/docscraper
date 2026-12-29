
# init(\_:)

Creates a type-erased hashable value that wraps the given instance.
```swift
init<H>(_ base: H) where H : Hashable
```

## Parameters

A hashable value to wrap.