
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
## Accessing Elements

- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-25iat)
- [first](https://docs.swift.org/latest/documentation/swift/array/first)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-53fvb)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-3kwny)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-4h7rl)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-3pmfg)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/array/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/array/randomelement(using:))