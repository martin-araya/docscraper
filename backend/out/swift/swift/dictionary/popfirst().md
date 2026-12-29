
# popFirst()

Removes and returns the first key-value pair of the dictionary if the dictionary isn’t empty.
```swift
mutating func popFirst() -> Element?
```

## Return Value

The first key-value pair of the dictionary if the dictionary is not empty; otherwise, `nil`.
## Discussion

The first element of the dictionary is not necessarily the first element added. Don’t expect any particular ordering of key-value pairs.
Averages to O(1) over many calls to `popFirst()`.
## Excluding Elements

- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/dropfirst(_:))
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/dictionary/drop(while:))
- [dropLast(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/droplast(_:))