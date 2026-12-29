
# allSatisfy(\_:)

Returns a Boolean value indicating whether every element of a sequence satisfies a given predicate.
```swift
func allSatisfy(_ predicate: (Element) throws -> Bool) rethrows -> Bool
```

## Parameters

A closure that takes an element of the sequence as its argument and returns a Boolean value that indicates whether the passed element satisfies a condition.
## Return Value

`true` if the sequence contains only elements that satisfy `predicate`; otherwise, `false`.
## Discussion

The following code uses this method to test whether all the names in an array have at least five characters:
```swift
let names = ["Sofia", "Camilla", "Martina", "Mateo", "Nicolás"]
let allHaveAtLeastFive = names.allSatisfy({ $0.count >= 5 })
// allHaveAtLeastFive == true
```

If the sequence is empty, this method returns `true`.
O(*n*), where *n* is the length of the sequence.
## Finding Characters

- [characters](https://docs.swift.org/latest/documentation/swift/string/characters)
- [utf8Span](https://docs.swift.org/latest/documentation/swift/string/utf8span)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/string/contains(_:))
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
- [min(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/min(_:_:))