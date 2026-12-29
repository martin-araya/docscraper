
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
## Accessing Keys and Values

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-8rfql)
- [subscript(\_:default:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:default:))
- [index(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/index(forkey:))
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-4bhoo)
- [keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.property)
- [values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.property)
- [first](https://docs.swift.org/latest/documentation/swift/dictionary/first)
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement(using:))
- [init(dictionaryLiteral:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(dictionaryliteral:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(_:))
- [indices](https://docs.swift.org/latest/documentation/swift/dictionary/indices)