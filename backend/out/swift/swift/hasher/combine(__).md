
# combine(\_:)

Adds the given value to this hasher, mixing its essential parts into the hasher state.
```swift
mutating func combine<H>(_ value: borrowing H) where H : Hashable, H : ~Copyable, H : ~Escapable
```

## Parameters

A value to add to the hasher.
## Adding Values

- [combine(bytes:)](https://docs.swift.org/latest/documentation/swift/hasher/combine(bytes:))