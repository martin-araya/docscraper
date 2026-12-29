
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

## Getting Characters and Bytes

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-lc0v)
- [last](https://docs.swift.org/latest/documentation/swift/string/last)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/string/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/string/randomelement(using:))