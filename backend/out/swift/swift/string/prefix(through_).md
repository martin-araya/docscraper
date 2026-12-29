
# prefix(through:)

Returns a subsequence from the start of the collection through the specified position.
```swift
func prefix(through position: Index) -> SubSequence
```

## Parameters

The index of the last element to include in the resulting subsequence. `position` must be a valid index of the collection that is not equal to the `endIndex` property.
## Return Value

A subsequence up to, and including, the given position.
## Discussion

The resulting subsequence *includes* the element at the position specified by the `through` parameter. The following example searches for the index of the number `40` in an array of integers, and then prints the prefix of the array up to, and including, that index:
```swift
let numbers = [10, 20, 30, 40, 50, 60]
if let i = numbers.firstIndex(of: 40) {
    print(numbers.prefix(through: i))
}
// Prints "[10, 20, 30, 40]"
```

Using the `prefix(through:)` method is equivalent to using a partial closed range as the collection’s subscript. The subscript notation is preferred over `prefix(through:)`.
```swift
if let i = numbers.firstIndex(of: 40) {
    print(numbers[...i])
}
// Prints "[10, 20, 30, 40]"
```

O(1)
## Getting Substrings

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-2so14)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4h7s3)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4al9c)
- [prefix(\_:)](https://docs.swift.org/latest/documentation/swift/string/prefix(_:))
- [prefix(upTo:)](https://docs.swift.org/latest/documentation/swift/string/prefix(upto:))
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/string/prefix(while:))
- [suffix(\_:)](https://docs.swift.org/latest/documentation/swift/string/suffix(_:))
- [suffix(from:)](https://docs.swift.org/latest/documentation/swift/string/suffix(from:))