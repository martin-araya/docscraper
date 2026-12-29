
# init(\_:)

Now that Range is conditionally a collection when Bound: Strideable, CountableRange is no longer needed. This is a deprecated initializer for any remaining uses of Range(countableRange).
```swift
init(_ other: Range<Bound>)
```

## Infrequently Used Functionality

- [init(uncheckedBounds:)](https://docs.swift.org/latest/documentation/swift/range/init(uncheckedbounds:))