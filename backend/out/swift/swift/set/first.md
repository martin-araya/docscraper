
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

## Accessing Individual Elements

- [randomElement()](https://docs.swift.org/latest/documentation/swift/set/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/set/randomelement(using:))