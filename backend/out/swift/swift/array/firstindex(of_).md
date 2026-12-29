
# firstIndex(of:)

Returns the first index where the specified value appears in the collection.
```swift
func firstIndex(of element: Element) -> Index?
```

## Parameters

An element to search for in the collection.
## Return Value

The first index where `element` is found. If `element` is not found in the collection, returns `nil`.
## Discussion

After using `firstIndex(of:)` to find the position of a particular element in a collection, you can use it to access the element by subscripting. This example shows how you can modify one of the names in an array of students.
```swift
var students = ["Ben", "Ivy", "Jordell", "Maxime"]
if let i = students.firstIndex(of: "Maxime") {
    students[i] = "Max"
}
print(students)
// Prints "["Ben", "Ivy", "Jordell", "Max"]"
```

O(*n*), where *n* is the length of the collection.
## Finding Elements

- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/array/contains(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/array/contains(where:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/array/allsatisfy(_:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/array/first(where:))
- [index(of:)](https://docs.swift.org/latest/documentation/swift/array/index(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/firstindex(where:))
- [last(where:)](https://docs.swift.org/latest/documentation/swift/array/last(where:))
- [lastIndex(of:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(of:))
- [lastIndex(where:)](https://docs.swift.org/latest/documentation/swift/array/lastindex(where:))
- [min()](https://docs.swift.org/latest/documentation/swift/array/min())
- [min(by:)](https://docs.swift.org/latest/documentation/swift/array/min(by:))
- [max()](https://docs.swift.org/latest/documentation/swift/array/max())
- [max(by:)](https://docs.swift.org/latest/documentation/swift/array/max(by:))