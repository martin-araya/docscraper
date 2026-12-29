
# prefix(\_:)

Returns a sequence, up to the specified maximum length, containing the initial elements of the sequence.
```swift
func prefix(_ maxLength: Int) -> PrefixSequence<Self>
```

## Parameters

The maximum number of elements to return. The value of `maxLength` must be greater than or equal to zero.
## Return Value

A sequence starting at the beginning of this sequence with at most `maxLength` elements.
## Discussion

If the maximum length exceeds the number of elements in the sequence, the result contains all the elements in the sequence.
```swift
let numbers = [1, 2, 3, 4, 5]
print(numbers.prefix(2))
// Prints "[1, 2]"
print(numbers.prefix(10))
// Prints "[1, 2, 3, 4, 5]"
```

O(1)
## Selecting Elements

- [prefix(while:)](https://docs.swift.org/latest/documentation/swift/sequence/prefix(while:))
- [suffix(\_:)](https://docs.swift.org/latest/documentation/swift/sequence/suffix(_:))