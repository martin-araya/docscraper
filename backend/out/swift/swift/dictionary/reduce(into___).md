
# reduce(into:\_:)

Returns the result of combining the elements of the sequence using the given closure.
```swift
func reduce<Result>(into initialResult: Result, _ updateAccumulatingResult: (_ partialResult: inout Result, Element) throws -> ()) rethrows -> Result
```

## Parameters

The value to use as the initial accumulating value.
A closure that updates the accumulating value with an element of the sequence.
## Return Value

The final accumulated value. If the sequence has no elements, the result is `initialResult`.
## Discussion

Use the `reduce(into:_:)` method to produce a single value from the elements of an entire sequence. For example, you can use this method on an array of integers to filter adjacent equal entries or count frequencies.
This method is preferred over `reduce(_:_:)` for efficiency when the result is a copy-on-write type, for example an Array or a Dictionary.
The `updateAccumulatingResult` closure is called sequentially with a mutable accumulating value initialized to `initialResult` and each element of the sequence. This example shows how to build a dictionary of letter frequencies of a string.
```swift
let letters = "abracadabra"
let letterCount = letters.reduce(into: [:]) { counts, letter in
    counts[letter, default: 0] += 1
}
// letterCount == ["a": 5, "b": 2, "r": 2, "c": 1, "d": 1]
```

When `letters.reduce(into:_:)` is called, the following steps occur:
1. The `updateAccumulatingResult` closure is called with the initial accumulating value—`[:]` in this case—and the first character of `letters`, modifying the accumulating value by setting `1` for the key `"a"`.
2. The closure is called again repeatedly with the updated accumulating value and each element of the sequence.
3. When the sequence is exhausted, the accumulating value is returned to the caller.

If the sequence has no elements, `updateAccumulatingResult` is never executed and `initialResult` is the result of the call to `reduce(into:_:)`.
O(*n*), where *n* is the length of the sequence.
## Transforming a Dictionary

- [mapValues(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/mapvalues(_:))
- [reduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/reduce(_:_:))
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/compactmap(_:))
- [compactMapValues(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/compactmapvalues(_:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/flatmap(_:)-i3ly)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/flatmap(_:)-6chv9)
- [sorted(by:)](https://docs.swift.org/latest/documentation/swift/dictionary/sorted(by:))
- [shuffled()](https://docs.swift.org/latest/documentation/swift/dictionary/shuffled())
- [shuffled(using:)](https://docs.swift.org/latest/documentation/swift/dictionary/shuffled(using:))