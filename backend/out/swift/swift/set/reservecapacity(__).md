
# reserveCapacity(\_:)

Reserves enough space to store the specified number of elements.
```swift
mutating func reserveCapacity(_ minimumCapacity: Int)
```

## Parameters

The requested number of elements to store.
## Discussion

If you are adding a known number of elements to a set, use this method to avoid multiple reallocations. This method ensures that the set has unique, mutable, contiguous storage, with space allocated for at least the requested number of elements.
Calling the `reserveCapacity(_:)` method on a set with bridged storage triggers a copy to contiguous storage even if the existing storage has room to store `minimumCapacity` elements.
## Adding Elements

- [insert(\_:)](https://docs.swift.org/latest/documentation/swift/set/insert(_:)-nads)
- [insert(\_:)](https://docs.swift.org/latest/documentation/swift/set/insert(_:)-yar4)
- [update(with:)](https://docs.swift.org/latest/documentation/swift/set/update(with:)-2n6tk)
- [update(with:)](https://docs.swift.org/latest/documentation/swift/set/update(with:)-7r2g)