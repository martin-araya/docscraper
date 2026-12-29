
# joined()

Returns the elements of this sequence of sequences, concatenated.
```swift
func joined() -> FlattenSequence<Self>
```

## Return Value

A flattened view of the elements of this sequence of sequences.
## Discussion

In this example, an array of three ranges is flattened so that the elements of each range can be iterated in turn.
```swift
let ranges = [0..<3, 8..<10, 15..<17]

// A for-in loop over 'ranges' accesses each range:
for range in ranges {
  print(range)
}
// Prints "0..<3"
// Prints "8..<10"
// Prints "15..<17"

// Use 'joined()' to access each element of each range:
for index in ranges.joined() {
    print(index, terminator: " ")
}
// Prints: "0 1 2 8 9 15 16"
```

## Splitting and Joining Elements

- [split(separator:maxSplits:omittingEmptySubsequences:)](https://docs.swift.org/latest/documentation/swift/array/split(separator:maxsplits:omittingemptysubsequences:)-3dgmv)
- [split(maxSplits:omittingEmptySubsequences:whereSeparator:)](https://docs.swift.org/latest/documentation/swift/array/split(maxsplits:omittingemptysubsequences:whereseparator:))
- [joined(separator:)](https://docs.swift.org/latest/documentation/swift/array/joined(separator:)-7uber)
- [joined(separator:)](https://docs.swift.org/latest/documentation/swift/array/joined(separator:)-5do1g)
- [joined(separator:)](https://docs.swift.org/latest/documentation/swift/array/joined(separator:)-1ckod)