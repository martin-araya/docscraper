
# randomElement()

Returns a random element of the collection.
```swift
func randomElement() -> Element?
```

## Return Value

A random element from the collection. If the collection is empty, the method returns `nil`.
## Discussion

Call `randomElement()` to select a random element from an array or another collection. This example picks a name at random from an array:
```swift
let names = ["Zoey", "Chloe", "Amani", "Amaia"]
let randomName = names.randomElement()!
// randomName == "Amani"
```

This method is equivalent to calling `randomElement(using:)`, passing in the system’s default random generator.
O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*n*), where *n* is the length of the collection.
## Accessing Elements

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-25iat)
- [first](https://docs.swift.org/latest/documentation/swift/array/first)
- [last](https://docs.swift.org/latest/documentation/swift/array/last)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-53fvb)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-3kwny)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-4h7rl)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-3pmfg)
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/array/randomelement(using:))