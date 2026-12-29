
# prefix(while:)

Returns a sequence containing the initial, consecutive elements that satisfy the given predicate.
```swift
func prefix(while predicate: (Element) throws -> Bool) rethrows -> [Element]
```

## Parameters

A closure that takes an element of the sequence as its argument and returns a Boolean value indicating whether the element should be included in the result.
## Return Value

A sequence of the initial, consecutive elements that satisfy `predicate`.
## Discussion

The following example uses the `prefix(while:)` method to find the positive numbers at the beginning of the `numbers` array. Every element of `numbers` up to, but not including, the first negative value is included in the result.
```swift
let numbers = [3, 7, 4, -2, 9, -6, 10, 1]
let positivePrefix = numbers.prefix(while: { $0 > 0 })
// positivePrefix == [3, 7, 4]
```

If `predicate` matches every element in the sequence, the resulting sequence contains every element of the sequence.
O(*k*), where *k* is the length of the result.
## Selecting Elements

- [prefix(\_:)](https://docs.swift.org/latest/documentation/swift/sequence/prefix(_:))
- [suffix(\_:)](https://docs.swift.org/latest/documentation/swift/sequence/suffix(_:))