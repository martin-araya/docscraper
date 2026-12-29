
# starts(with:)

Returns a Boolean value indicating whether the initial elements of the sequence are the same as the elements in another sequence.
```swift
func starts<PossiblePrefix>(with possiblePrefix: PossiblePrefix) -> Bool where PossiblePrefix : Sequence, Self.Element == PossiblePrefix.Element
```

## Parameters

A sequence to compare to this sequence.
## Return Value

`true` if the initial elements of the sequence are the same as the elements of `possiblePrefix`; otherwise, `false`. If `possiblePrefix` has no elements, the return value is `true`.
## Discussion

This example tests whether one countable range begins with the elements of another countable range.
```swift
let a = 1...3
let b = 1...10

print(b.starts(with: a))
// Prints "true"
```

Passing a sequence with no elements or an empty collection as `possiblePrefix` always results in `true`.
```swift
print(b.starts(with: []))
// Prints "true"
```

O(*m*), where *m* is the lesser of the length of the sequence and the length of `possiblePrefix`.
## Comparing Arrays

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/==(_:_:))
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/!=(_:_:))
- [elementsEqual(\_:)](https://docs.swift.org/latest/documentation/swift/array/elementsequal(_:))
- [elementsEqual(\_:by:)](https://docs.swift.org/latest/documentation/swift/array/elementsequal(_:by:))
- [starts(with:by:)](https://docs.swift.org/latest/documentation/swift/array/starts(with:by:))
- [lexicographicallyPrecedes(\_:)](https://docs.swift.org/latest/documentation/swift/array/lexicographicallyprecedes(_:))
- [lexicographicallyPrecedes(\_:by:)](https://docs.swift.org/latest/documentation/swift/array/lexicographicallyprecedes(_:by:))