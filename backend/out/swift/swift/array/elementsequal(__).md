
# elementsEqual(\_:)

Returns a Boolean value indicating whether this sequence and another sequence contain the same elements in the same order.
```swift
func elementsEqual<OtherSequence>(_ other: OtherSequence) -> Bool where OtherSequence : Sequence, Self.Element == OtherSequence.Element
```

## Parameters

A sequence to compare to this sequence.
## Return Value

`true` if this sequence and `other` contain the same elements in the same order.
## Discussion

At least one of the sequences must be finite.
This example tests whether one countable range shares the same elements as another countable range and an array.
```swift
let a = 1...3
let b = 1...10

print(a.elementsEqual(b))
// Prints "false"
print(a.elementsEqual([1, 2, 3]))
// Prints "true"
```

O(*m*), where *m* is the lesser of the length of the sequence and the length of `other`.
## Comparing Arrays

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/==(_:_:))
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/!=(_:_:))
- [elementsEqual(\_:by:)](https://docs.swift.org/latest/documentation/swift/array/elementsequal(_:by:))
- [starts(with:)](https://docs.swift.org/latest/documentation/swift/array/starts(with:))
- [starts(with:by:)](https://docs.swift.org/latest/documentation/swift/array/starts(with:by:))
- [lexicographicallyPrecedes(\_:)](https://docs.swift.org/latest/documentation/swift/array/lexicographicallyprecedes(_:))
- [lexicographicallyPrecedes(\_:by:)](https://docs.swift.org/latest/documentation/swift/array/lexicographicallyprecedes(_:by:))