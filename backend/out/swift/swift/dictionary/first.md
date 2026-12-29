
# first

The first element of the collection.
```swift
var first: Element? { get }
```

## Discussion

If the collection is empty, the value of this property is `nil`.
```swift
let numbers = [10, 20, 30, 40, 50]
if let firstNumber = numbers.first {
    print(firstNumber)
}
// Prints "10"
```

## Accessing Keys and Values

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-8rfql)
- [subscript(\_:default:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:default:))
- [index(forKey:)](https://docs.swift.org/latest/documentation/swift/dictionary/index(forkey:))
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/subscript(_:)-4bhoo)
- [keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.property)
- [values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.property)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/dictionary/randomelement(using:))
- [init(dictionaryLiteral:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(dictionaryliteral:))
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/dictionary/init(_:))
- [indices](https://docs.swift.org/latest/documentation/swift/dictionary/indices)