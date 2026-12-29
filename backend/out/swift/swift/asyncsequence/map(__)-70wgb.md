
# map(\_:)

Creates an asynchronous sequence that maps the given error-throwing closure over the asynchronous sequence’s elements.
```swift
@preconcurrency func map<Transformed>(_ transform: @Sendable @escaping (Element) async throws -> Transformed) -> AsyncThrowingMapSequence<Self, Transformed>
```

## Parameters

A mapping closure. `transform` accepts an element of this sequence as its parameter and returns a transformed value of the same or of a different type. `transform` can also throw an error, which ends the transformed sequence.
## Return Value

An asynchronous sequence that contains, in order, the elements produced by the `transform` closure.
## Discussion

Use the `map(_:)` method to transform every element received from a base asynchronous sequence. Typically, you use this to transform from one type of element to another.
In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `5`. The closure provided to the `map(_:)` method takes each `Int` and looks up a corresponding `String` from a `romanNumeralDict` dictionary. This means the outer `` for await in `` loop iterates over `String` instances instead of the underlying `Int` values that `Counter` produces. Also, the dictionary doesn’t provide a key for `4`, and the closure throws an error for any key it can’t look up, so receiving this value from `Counter` ends the modified sequence with an error.
```swift
let romanNumeralDict: [Int: String] =
    [1: "I", 2: "II", 3: "III", 5: "V"]

do {
    let stream = Counter(howHigh: 5)
        .map { (value) throws -> String in
            guard let roman = romanNumeralDict[value] else {
                throw MyError()
            }
            return roman
        }
    for try await numeral in stream {
        print(numeral, terminator: " ")
    }
} catch {
    print("Error: \(error)")
}
// Prints "I II III Error: MyError() "
```

## Transforming a Sequence

- [map(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/map(_:)-1q1k3)
- [AsyncMapSequence](https://docs.swift.org/latest/documentation/swift/asyncmapsequence)
- [AsyncThrowingMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingmapsequence)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/compactmap(_:)-gfdq)
- [AsyncCompactMapSequence](https://docs.swift.org/latest/documentation/swift/asynccompactmapsequence)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/compactmap(_:)-1f8zn)
- [AsyncThrowingCompactMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingcompactmapsequence)
- [AsyncFlatMapSequence](https://docs.swift.org/latest/documentation/swift/asyncflatmapsequence)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-5rn1j)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-54rrt)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-4bl9a)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/flatmap(_:)-5j8ra)
- [AsyncThrowingFlatMapSequence](https://docs.swift.org/latest/documentation/swift/asyncthrowingflatmapsequence)
- [reduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/reduce(_:_:))
- [reduce(into:\_:)](https://docs.swift.org/latest/documentation/swift/asyncsequence/reduce(into:_:))