
# suffix(\_:)

Returns a subsequence, up to the given maximum length, containing the final elements of the sequence.
```swift
func suffix(_ maxLength: Int) -> [Element]
```

## Parameters

The maximum number of elements to return. The value of `maxLength` must be greater than or equal to zero.
## Discussion

The sequence must be finite. If the maximum length exceeds the number of elements in the sequence, the result contains all the elements in the sequence.
```swift
let numbers = [1, 2, 3, 4, 5]
print(numbers.suffix(2))
// Prints "[4, 5]"
print(numbers.suffix(10))
// Prints "[1, 2, 3, 4, 5]"
```

O(*n*), where *n* is the length of the sequence.
## Selecting Elements

- [prefix(\_:)](https://docs.swift.org/latest/documentation/swift/sequence/prefix(_:))
- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/sequence/prefix(while:))