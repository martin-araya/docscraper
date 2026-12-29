
# shuffled()

Returns the elements of the sequence, shuffled.
```swift
func shuffled() -> [Element]
```

## Return Value

A shuffled array of this sequence’s elements.
## Discussion

For example, you can shuffle the numbers between `0` and `9` by calling the `shuffled()` method on that range:
```swift
let numbers = 0...9
let shuffledNumbers = numbers.shuffled()
// shuffledNumbers == [1, 7, 6, 2, 8, 9, 4, 3, 5, 0]
```

This method is equivalent to calling `shuffled(using:)`, passing in the system’s default random generator.
O(*n*), where *n* is the length of the sequence.
## Reordering an Array’s Elements

- [sort()](https://docs.swift.org/latest/documentation/swift/array/sort())
- [sort(by:)](https://docs.swift.org/latest/documentation/swift/array/sort(by:))
- [sorted()](https://docs.swift.org/latest/documentation/swift/array/sorted())
- [sorted(by:)](https://docs.swift.org/latest/documentation/swift/array/sorted(by:))
- [reverse()](https://docs.swift.org/latest/documentation/swift/array/reverse())
- [reversed()](https://docs.swift.org/latest/documentation/swift/array/reversed())
- [shuffle()](https://docs.swift.org/latest/documentation/swift/array/shuffle())
- [shuffle(using:)](https://docs.swift.org/latest/documentation/swift/array/shuffle(using:))
- [shuffled(using:)](https://docs.swift.org/latest/documentation/swift/array/shuffled(using:))
- [partition(by:)](https://docs.swift.org/latest/documentation/swift/array/partition(by:)-90po8)
- [swapAt(\_:\_:)](https://docs.swift.org/latest/documentation/swift/array/swapat(_:_:))