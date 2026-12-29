
# min(by:)

Returns the minimum element in the sequence, using the given predicate as the comparison between elements.
```swift
@warn_unqualified_access func min(by areInIncreasingOrder: (Element, Element) throws -> Bool) rethrows -> Element?
```

## Parameters

A predicate that returns `true` if its first argument should be ordered before its second argument; otherwise, `false`.
## Return Value

The sequence’s minimum element, according to `areInIncreasingOrder`. If the sequence has no elements, returns `nil`.
## Discussion

The predicate must be a *strict weak ordering* over the elements. That is, for any elements `a`, `b`, and `c`, the following conditions must hold:
- `` areInIncreasingOrder(a, a) `` is always `false`. (Irreflexivity)
- If `` areInIncreasingOrder(a, b) `` and `` areInIncreasingOrder(b, c) `` are both `true`, then `` areInIncreasingOrder(a, c) `` is also `true`. (Transitive comparability)
- Two elements are *incomparable* if neither is ordered before the other according to the predicate. If `a` and `b` are incomparable, and `b` and `c` are incomparable, then `a` and `c` are also incomparable. (Transitive incomparability)

This example shows how to use the `min(by:)` method on a dictionary to find the key-value pair with the lowest value.
```swift
let hues = ["Heliotrope": 296, "Coral": 16, "Aquamarine": 156]
let leastHue = hues.min { a, b in a.value < b.value }
print(leastHue)
// Prints "Optional((key: "Coral", value: 16))"
```

O(*n*), where *n* is the length of the sequence.
## Finding Characters

- [characters](https://docs.swift.org/latest/documentation/swift/string/characters)
- [utf8Span](https://docs.swift.org/latest/documentation/swift/string/utf8span)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/string/contains(_:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/string/allsatisfy(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/string/contains(where:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/string/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/string/firstindex(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/string/firstindex(where:))
- [last(where:)](https://docs.swift.org/latest/documentation/swift/string/last(where:))
- [lastIndex(of:)](https://docs.swift.org/latest/documentation/swift/string/lastindex(of:))
- [lastIndex(where:)](https://docs.swift.org/latest/documentation/swift/string/lastindex(where:))
- [max()](https://docs.swift.org/latest/documentation/swift/string/max())
- [max(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/max(_:_:))
- [max(by:)](https://docs.swift.org/latest/documentation/swift/string/max(by:))
- [min()](https://docs.swift.org/latest/documentation/swift/string/min())