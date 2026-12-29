
# init(\_:)

Now that Range is conditionally a collection when Bound: Strideable, CountableRange is no longer needed. This is a deprecated initializer for any remaining uses of Range(countableRange).
```swift
init(_ other: ClosedRange<Bound>)
```