
# drop(while:)

Returns a subsequence by skipping elements while `predicate` returns `true` and returning the remaining elements.
```swift
func drop(while predicate: (Element) throws -> Bool) rethrows -> SubSequence
```

## Parameters

A closure that takes an element of the sequence as its argument and returns `true` if the element should be skipped or `false` if it should be included. Once the predicate returns `false` it will not be called again.
## Discussion

O(*n*), where *n* is the length of the collection.
## Excluding Elements

- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/array/dropfirst(_:))
- [dropLast(\_:)](https://docs.swift.org/latest/documentation/swift/array/droplast(_:))