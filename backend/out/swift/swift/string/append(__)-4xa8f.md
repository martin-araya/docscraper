
# append(\_:)

Appends the given string to this string.
```swift
mutating func append(_ other: String)
```

## Parameters

Another string.
## Discussion

The following example builds a customized greeting by using the `append(_:)` method:
```swift
var greeting = "Hello, "
if let name = getUserName() {
    greeting.append(name)
} else {
    greeting.append("friend")
}
print(greeting)
// Prints "Hello, friend"
```

## Appending Strings and Characters

- [append(\_:)](https://docs.swift.org/latest/documentation/swift/string/append(_:)-4xi3j)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-oxek)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-9vb4t)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-7est5)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-9foms)
- [reserveCapacity(\_:)](https://docs.swift.org/latest/documentation/swift/string/reservecapacity(_:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:))
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+=(_:_:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-6h59y)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-n329)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-9fm57)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+=(_:_:)-676gx)