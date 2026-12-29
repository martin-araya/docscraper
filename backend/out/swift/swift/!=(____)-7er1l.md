
# !=(\_:\_:)

Returns a Boolean value indicating whether any corresponding components of the two tuples are not equal.
```swift
func != <A, B>(lhs: (A, B), rhs: (A, B)) -> Bool where A : Equatable, B : Equatable
```

## Parameters

A tuple of `Equatable` elements.
Another tuple of elements of the same type as `lhs`.
## Discussion

For two tuples to compare as equal, each corresponding pair of components must be equal. The following example compares tuples made up of 2 components:
```swift
let a = ("a", 1)
let b = ("a", 1)
print(a != b)
// Prints "false"

let c = ("a", 2)
print(a != c)
// Prints "true"
```

## Tuple Comparison

- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-958in)
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-2htbb)
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-h88g)
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-7lhq7)
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-1hbor)
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-1ud2a)
- [==(\_:\_:)](https://docs.swift.org/latest/documentation/swift/==(_:_:)-9kf9y)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/!=(_:_:)-18co7)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/!=(_:_:)-754t2)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/!=(_:_:)-7ao4l)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/!=(_:_:)-4fzl6)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/!=(_:_:)-3nrcc)
- [!=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/!=(_:_:)-1mxms)