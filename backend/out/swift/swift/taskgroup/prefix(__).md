
# prefix(\_:)

Returns an asynchronous sequence, up to the specified maximum length, containing the initial elements of the base asynchronous sequence.
```swift
func prefix(_ count: Int) -> AsyncPrefixSequence<Self>
```

## Parameters

The maximum number of elements to return. The value of `count` must be greater than or equal to zero.
## Return Value

An asynchronous sequence starting at the beginning of the base sequence with at most `count` elements.
## Discussion

Use `prefix(_:)` to reduce the number of elements produced by the asynchronous sequence.
In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `10`. The `prefix(_:)` method causes the modified sequence to pass through the first six values, then end.
```swift
for await number in Counter(howHigh: 10).prefix(6) {
    print(number, terminator: " ")
}
// Prints "1 2 3 4 5 6 "
```

If the count passed to `prefix(_:)` exceeds the number of elements in the base sequence, the result contains all of the elements in the sequence.
## Accessing an Asynchronous Sequence of Results

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/taskgroup/makeasynciterator())
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/allsatisfy(_:))
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/compactmap(_:)-944od)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/compactmap(_:)-7mgj1)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/taskgroup/contains(where:))
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/taskgroup/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/dropfirst(_:))
- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/filter(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/taskgroup/first(where:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/flatmap(_:)-vhi3)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/map(_:)-58nsr)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/map(_:)-4a4kq)
- [max()](https://docs.swift.org/latest/documentation/swift/taskgroup/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/taskgroup/max(by:))