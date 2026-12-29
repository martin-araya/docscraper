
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
## Finding Elements

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/set/subscript(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/set/contains(where:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/set/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/set/firstindex(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/set/firstindex(where:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/set/index(of:))
- [min()](https://docs.swift.org/latest/documentation/swift/set/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/set/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/set/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/set/max(by:))