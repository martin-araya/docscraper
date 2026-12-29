
# drop(while:)

Omits elements from the base asynchronous sequence until a given closure returns false, after which it passes through all remaining elements.
```swift
@preconcurrency func drop(while predicate: @Sendable @escaping (Element) async -> Bool) -> AsyncDropWhileSequence<Self>
```

## Parameters

A closure that takes an element as a parameter and returns a Boolean value indicating whether to drop the element from the modified sequence.
## Return Value

An asynchronous sequence that skips over values from the base sequence until the provided closure returns `false`.
## Discussion

Use `drop(while:)` to omit elements from an asynchronous sequence until the element received meets a condition you specify.
In this example, an asynchronous sequence called `Counter` produces `Int` values from `1` to `10`. The `drop(while:)` method causes the modified sequence to ignore received values until it encounters one that is divisible by `3`:
```swift
let stream = Counter(howHigh: 10)
    .drop { $0 % 3 != 0 }
for await number in stream {
    print(number, terminator: " ")
}
// Prints "3 4 5 6 7 8 9 10 "
```

After the predicate returns `false`, the sequence never executes it again, and from then on the sequence passes through elements from its underlying sequence as-is.
## Accessing an Asynchronous Sequence of Results

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/taskgroup/makeasynciterator())
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/allsatisfy(_:))
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/compactmap(_:)-944od)
- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/compactmap(_:)-7mgj1)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/taskgroup/contains(where:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/dropfirst(_:))
- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/filter(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/taskgroup/first(where:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/flatmap(_:)-vhi3)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/map(_:)-58nsr)
- [map(\_:)](https://docs.swift.org/latest/documentation/swift/taskgroup/map(_:)-4a4kq)
- [max()](https://docs.swift.org/latest/documentation/swift/taskgroup/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/taskgroup/max(by:))
- [min()](https://docs.swift.org/latest/documentation/swift/taskgroup/min())