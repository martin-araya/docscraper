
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
## Transforming a Set

- [compactMap(\_:)](https://docs.swift.org/latest/documentation/swift/set/compactmap(_:))
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/set/flatmap(_:)-i3my)
- [flatMap(\_:)](https://docs.swift.org/latest/documentation/swift/set/flatmap(_:)-6chuh)
- [reduce(\_:\_:)](https://docs.swift.org/latest/documentation/swift/set/reduce(_:_:))
- [reduce(into:\_:)](https://docs.swift.org/latest/documentation/swift/set/reduce(into:_:))
- [sorted()](https://docs.swift.org/latest/documentation/swift/set/sorted())
- [sorted(by:)](https://docs.swift.org/latest/documentation/swift/set/sorted(by:))
- [shuffled(using:)](https://docs.swift.org/latest/documentation/swift/set/shuffled(using:))
- [lazy](https://docs.swift.org/latest/documentation/swift/set/lazy)