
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

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/array/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/array/contains(where:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/array/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/array/firstindex(of:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/array/index(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/firstindex(where:))
- [last(where:)](https://docs.swift.org/latest/documentation/swift/array/last(where:))
- [lastIndex(of:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(of:))
- [lastIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(where:))
- [min()](https://docs.swift.org/latest/documentation/swift/array/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/array/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/array/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/array/max(by:))