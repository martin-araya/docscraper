
# joined(separator:)

Returns the concatenated elements of this sequence of sequences, inserting the given separator between each element.
```swift
func joined<Separator>(separator: Separator) -> JoinedSequence<Self> where Separator : Sequence, Separator.Element == Self.Element.Element
```

## Parameters

A sequence to insert between each of this sequence’s elements.
## Return Value

The joined sequence of elements.
## Discussion

This example shows how an array of `[Int]` instances can be joined, using another `[Int]` instance as the separator:
```swift
let nestedNumbers = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
let joined = nestedNumbers.joined(separator: [-1, -2])
print(Array(joined))
// Prints "[1, 2, 3, -1, -2, 4, 5, 6, -1, -2, 7, 8, 9]"
```

## Splitting and Joining Elements

- [split(separator:maxSplits:omittingEmptySubsequences:)](https://docs.swift.org/latest/documentation/swift/array/split(separator:maxsplits:omittingemptysubsequences:)-3dgmv)
- [split(maxSplits:omittingEmptySubsequences:whereSeparator:)](https://docs.swift.org/latest/documentation/swift/array/split(maxsplits:omittingemptysubsequences:whereseparator:))
- [joined()](https://docs.swift.org/latest/documentation/swift/array/joined())
- [joined(separator:)](https://docs.swift.org/latest/documentation/swift/array/joined(separator:)-5do1g)
- [joined(separator:)](https://docs.swift.org/latest/documentation/swift/array/joined(separator:)-1ckod)