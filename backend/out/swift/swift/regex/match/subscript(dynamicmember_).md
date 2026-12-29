
# subscript(dynamicMember:)

Accesses a capture by its name or number.
```swift
subscript<T>(dynamicMember keyPath: KeyPath<Output, T>) -> T { get }
```