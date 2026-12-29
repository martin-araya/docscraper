
# map(\_:)

Returns an array containing the results of mapping the given closure over the sequence’s elements.
```swift
func map<T, E>(_ transform: (Element) throws(E) -> T) throws(E) -> [T] where E : Error
```

## Parameters

A mapping closure. `transform` accepts an element of this sequence as its parameter and returns a transformed value of the same or of a different type.
## Return Value

An array containing the transformed elements of this sequence.
## Discussion

In this example, `map` is used first to convert the names in the array to lowercase strings and then to count their characters.
```swift
let cast = ["Vivien", "Marlon", "Kim", "Karl"]
let lowercaseNames = cast.map { $0.lowercased() }
// 'lowercaseNames' == ["vivien", "marlon", "kim", "karl"]
let letterCounts = cast.map { $0.count }
// 'letterCounts' == [6, 6, 3, 4]
```

O(*n*), where *n* is the length of the sequence.
## Transforming a Sequence

- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/sequence/compactmap(_:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/sequence/flatmap(_:)-jo2y)
- [reduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/sequence/reduce(_:_:))
- [reduce(into:\_:)](https://docs.swift.org/latest/documentation/swift/sequence/reduce(into:_:))
- [lazy](https://docs.swift.org/latest/documentation/swift/sequence/lazy)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/sequence/flatmap(_:)-383uq)