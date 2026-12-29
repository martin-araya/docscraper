
# isEmpty

A Boolean value that indicates whether the dictionary is empty.
```swift
var isEmpty: Bool { get }
```

## Discussion

Dictionaries are empty when created with an initializer or an empty dictionary literal.
```swift
var frequencies: [String: Int] = [:]
print(frequencies.isEmpty)
// Prints "true"
```

## Inspecting a Dictionary

- [count](https://docs.swift.org/latest/documentation/swift/dictionary/count)
- [capacity](https://docs.swift.org/latest/documentation/swift/dictionary/capacity)