
# shuffle()

Shuffles the collection in place.
```swift
mutating func shuffle()
```

## Discussion

Use the `shuffle()` method to randomly reorder the elements of an array.
```swift
var names = ["Alejandro", "Camila", "Diego", "Luciana", "Luis", "Sofía"]
names.shuffle()
// names == ["Luis", "Camila", "Luciana", "Sofía", "Alejandro", "Diego"]
```

This method is equivalent to calling `shuffle(using:)`, passing in the system’s default random generator.
O(*n*), where *n* is the length of the collection.
## Reordering an Array’s Elements

- [sort()](https://docs.swift.org/latest/documentation/swift/array/sort())
- [sort(by:)](https://docs.swift.org/latest/documentation/swift/array/sort(by:))
- [sorted()](https://docs.swift.org/latest/documentation/swift/array/sorted())
- [sorted(by:)](https://docs.swift.org/latest/documentation/swift/array/sorted(by:))
- [reverse()](https://docs.swift.org/latest/documentation/swift/array/reverse())
- [reversed()](https://docs.swift.org/latest/documentation/swift/array/reversed())
- [shuffle(using:)](https://docs.swift.org/latest/documentation/swift/array/shuffle(using:))
- [shuffled()](https://docs.swift.org/latest/documentation/swift/array/shuffled())
- [shuffled(using:)](https://docs.swift.org/latest/documentation/swift/array/shuffled(using:))
- [partition(by:)](https://docs.swift.org/latest/documentation/swift/array/partition(by:)-90po8)
- [swapAt(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/swapat(_:_:))