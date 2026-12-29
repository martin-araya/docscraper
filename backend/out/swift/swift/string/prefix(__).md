
# prefix(\_:)

Returns a subsequence, up to the specified maximum length, containing the initial elements of the collection.
```swift
func prefix(_ maxLength: Int) -> SubSequence
```

## Parameters

The maximum number of elements to return. `maxLength` must be greater than or equal to zero.
## Return Value

A subsequence starting at the beginning of this collection with at most `maxLength` elements.
## Discussion

If the maximum length exceeds the number of elements in the collection, the result contains all the elements in the collection.
```swift
let numbers = [1, 2, 3, 4, 5]
print(numbers.prefix(2))
// Prints "[1, 2]"
print(numbers.prefix(10))
// Prints "[1, 2, 3, 4, 5]"
```

O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*k*), where *k* is the number of elements to select from the beginning of the collection.
## Getting Substrings

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-2so14)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4h7s3)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4al9c)
- [prefix(through:)](https://docs.swift.org/latest/documentation/swift/string/prefix(through:))
- [prefix(upTo:)](https://docs.swift.org/latest/documentation/swift/string/prefix(upto:))
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/string/prefix(while:))
- [suffix(\_:)](https://docs.swift.org/latest/documentation/swift/string/suffix(_:))
- [suffix(from:)](https://docs.swift.org/latest/documentation/swift/string/suffix(from:))