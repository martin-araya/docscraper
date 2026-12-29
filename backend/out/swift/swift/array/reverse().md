
# reverse()

Reverses the elements of the collection in place.
```swift
mutating func reverse()
```

## Discussion

The following example reverses the elements of an array of characters:
```swift
var characters: [Character] = ["C", "a", "f", "é"]
characters.reverse()
print(characters)
// Prints "["é", "f", "a", "C"]"
```

O(*n*), where *n* is the number of elements in the collection.
## Reordering an Array’s Elements

- [sort()](https://docs.swift.org/latest/documentation/swift/array/sort())
- [sort(by:)](https://docs.swift.org/latest/documentation/swift/array/sort(by:))
- [sorted()](https://docs.swift.org/latest/documentation/swift/array/sorted())
- [sorted(by:)](https://docs.swift.org/latest/documentation/swift/array/sorted(by:))
- [reversed()](https://docs.swift.org/latest/documentation/swift/array/reversed())
- [shuffle()](https://docs.swift.org/latest/documentation/swift/array/shuffle())
- [shuffle(using:)](https://docs.swift.org/latest/documentation/swift/array/shuffle(using:))
- [shuffled()](https://docs.swift.org/latest/documentation/swift/array/shuffled())
- [shuffled(using:)](https://docs.swift.org/latest/documentation/swift/array/shuffled(using:))
- [partition(by:)](https://docs.swift.org/latest/documentation/swift/array/partition(by:)-90po8)
- [swapAt(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/swapat(_:_:))