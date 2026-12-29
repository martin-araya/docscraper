
# reserveCapacity(\_:)

Reserves enough space in the string’s underlying storage to store the specified number of ASCII characters.
```swift
mutating func reserveCapacity(_ n: Int)
```

## Parameters

The minimum number of ASCII character’s worth of storage to allocate.
## Discussion

Because each character in a string can require more than a single ASCII character’s worth of storage, additional allocation may be necessary when adding characters to a string after a call to `reserveCapacity(_:)`.
O(*n*)
## Appending Strings and Characters

- [append(\_:)](https://docs.swift.org/latest/documentation/swift/string/append(_:)-4xa8f)
- [append(\_:)](https://docs.swift.org/latest/documentation/swift/string/append(_:)-4xi3j)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-oxek)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-9vb4t)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-7est5)
- [append(contentsOf:)](https://docs.swift.org/latest/documentation/swift/string/append(contentsof:)-9foms)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:))
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+=(_:_:))
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-6h59y)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-n329)
- [+(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+(_:_:)-9fm57)
- [+=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/+=(_:_:)-676gx)