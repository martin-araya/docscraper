
# elementsEqual(\_:by:)

Returns a Boolean value indicating whether this sequence and another sequence contain equivalent elements in the same order, using the given predicate as the equivalence test.
```swift
func elementsEqual<OtherSequence>(_ other: OtherSequence, by areEquivalent: (Element, OtherSequence.Element) throws -> Bool) rethrows -> Bool where OtherSequence : Sequence
```

## Parameters

A sequence to compare to this sequence.
A predicate that returns `true` if its two arguments are equivalent; otherwise, `false`.
## Return Value

`true` if this sequence and `other` contain equivalent items, using `areEquivalent` as the equivalence test; otherwise, `false.`
## Discussion

At least one of the sequences must be finite.
The predicate must be an *equivalence relation* over the elements. That is, for any elements `a`, `b`, and `c`, the following conditions must hold:
- `` areEquivalent(a, a) `` is always `true`. (Reflexivity)
- `` areEquivalent(a, b) `` implies `` areEquivalent(b, a) ``. (Symmetry)
- If `` areEquivalent(a, b) `` and `` areEquivalent(b, c) `` are both `true`, then `` areEquivalent(a, c) `` is also `true`. (Transitivity)

O(*m*), where *m* is the lesser of the length of the sequence and the length of `other`.
## Comparing Arrays

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/==(_:_:))
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/!=(_:_:))
- [elementsEqual(\_:)](https://docs.swift.org/latest/documentation/swift/array/elementsequal(_:))
- [starts(with:)](https://docs.swift.org/latest/documentation/swift/array/starts(with:))
- [starts(with:by:)](https://docs.swift.org/latest/documentation/swift/array/starts(with:by:))
- [lexicographicallyPrecedes(\_:)](https://docs.swift.org/latest/documentation/swift/array/lexicographicallyprecedes(_:))
- [lexicographicallyPrecedes(\_:by:)](https://docs.swift.org/latest/documentation/swift/array/lexicographicallyprecedes(_:by:))