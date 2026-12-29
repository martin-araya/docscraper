
# suffix(\_:)

Returns a subsequence, up to the given maximum length, containing the final elements of the collection.
```swift
func suffix(_ maxLength: Int) -> SubSequence
```

## Parameters

The maximum number of elements to return. `maxLength` must be greater than or equal to zero.
## Return Value

A subsequence terminating at the end of the collection with at most `maxLength` elements.
## Discussion

If the maximum length exceeds the number of elements in the collection, the result contains the entire collection.
```swift
let numbers = [1, 2, 3, 4, 5]
print(numbers.suffix(2))
// Prints "[4, 5]"
print(numbers.suffix(10))
// Prints "[1, 2, 3, 4, 5]"
```

O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*k*), where *k* is equal to `maxLength`.
## Getting Substrings

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-2so14)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4h7s3)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-4al9c)
- [prefix(\_:)](https://docs.swift.org/latest/documentation/swift/string/prefix(_:))
- [prefix(through:)](https://docs.swift.org/latest/documentation/swift/string/prefix(through:))
- [prefix(upTo:)](https://docs.swift.org/latest/documentation/swift/string/prefix(upto:))
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/string/prefix(while:))
- [suffix(from:)](https://docs.swift.org/latest/documentation/swift/string/suffix(from:))