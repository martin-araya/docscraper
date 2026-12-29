
# compactMap(\_:)

Creates an asynchronous sequence that maps an error-throwing closure over the base sequence’s elements, omitting results that don’t return a value.
```swift
@preconcurrency func compactMap<ElementOfResult>(_ transform: @Sendable @escaping (Element) async throws -> ElementOfResult?) -> AsyncThrowingCompactMapSequence<Self, ElementOfResult>
```

## Parameters

An error-throwing mapping closure. `transform` accepts an element of this sequence as its parameter and returns a transformed value of the same or of a different type. If `transform` throws an error, the sequence ends.
## Return Value

An asynchronous sequence that contains, in order, the non-`nil` elements produced by the `transform` closure. The sequence ends either when the base sequence ends or when `transform` throws an error.
## Discussion

Use the `compactMap(_:)` method to transform every element received from a base asynchronous sequence, while also discarding any `nil` results from the closure. Typically, you use this to transform from one type of element to another.
In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `5`. The closure provided to the `compactMap(_:)` method takes each `Int` and looks up a corresponding `String` from a `romanNumeralDict` dictionary. Since there is no key for `4`, the closure returns `nil` in this case, which `compactMap(_:)` omits from the transformed asynchronous sequence. When the value is `5`, the closure throws `MyError`, terminating the sequence.
```swift
let romanNumeralDict: [Int: String] =
    [1: "I", 2: "II", 3: "III", 5: "V"]

do {
    let stream = Counter(howHigh: 5)
        .compactMap { (value) throws -> String? in
            if value == 5 {
                throw MyError()
            }
            return romanNumeralDict[value]
        }
    for try await numeral in stream {
        print(numeral, terminator: " ")
    }
} catch {
    print("Error: \(error)")
}
// Prints "I II III Error: MyError() "
```

## Accessing an Asynchronous Sequence of Results

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/makeasynciterator())
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/allsatisfy(_:))
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/compactmap(_:)-7mgi5)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/contains(where:))
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/dropfirst(_:))
- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/filter(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/first(where:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-dwsi)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-319er)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-8ved0)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/flatmap(_:)-vhiz)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/map(_:)-58nrv)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/map(_:)-4a4ju)