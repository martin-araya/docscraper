
# endIndex

The array’s “past the end” position—that is, the position one greater than the last valid subscript argument.
```swift
var endIndex: Int { get }
```

## Discussion

When you need a range that includes the last element of an array, use the half-open range operator (`..<`) with `endIndex`. The `..<` operator creates a range that doesn’t include the upper bound, so it’s always safe to use with `endIndex`. For example:
```swift
let numbers = [10, 20, 30, 40, 50]
if let i = numbers.firstIndex(of: 30) {
    print(numbers[i ..< numbers.endIndex])
}
// Prints "[30, 40, 50]"
```

If the array is empty, `endIndex` is equal to `startIndex`.
## Manipulating Indices

- [startIndex](https://docs.swift.org/latest/documentation/swift/array/startindex)
- [index(after:)](https://docs.swift.org/latest/documentation/swift/array/index(after:))
- [formIndex(after:)](https://docs.swift.org/latest/documentation/swift/array/formindex(after:))
- [index(before:)](https://docs.swift.org/latest/documentation/swift/array/index(before:))
- [formIndex(before:)](https://docs.swift.org/latest/documentation/swift/array/formindex(before:))
- [index(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/array/index(_:offsetby:))
- [formIndex(\_:offsetBy:)](https://docs.swift.org/latest/documentation/swift/array/formindex(_:offsetby:))
- [index(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/array/index(_:offsetby:limitedby:))
- [formIndex(\_:offsetBy:limitedBy:)](https://docs.swift.org/latest/documentation/swift/array/formindex(_:offsetby:limitedby:))
- [distance(from:to:)](https://docs.swift.org/latest/documentation/swift/array/distance(from:to:))