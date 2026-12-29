
# last

The last element of the collection.
```swift
var last: Element? { get }
```

## Discussion

If the collection is empty, the value of this property is `nil`.
```swift
let numbers = [10, 20, 30, 40, 50]
if let lastNumber = numbers.last {
    print(lastNumber)
}
// Prints "50"
```

O(1)
## Getting Characters and Bytes

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/string/subscript(_:)-lc0v)
- [first](https://docs.swift.org/latest/documentation/swift/string/first)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/string/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/string/randomelement(using:))