
# subscript(\_:)

Accesses the element at the specified position.
```swift
subscript(index: Int) -> Element { get set }
```

## Parameters

The position of the element to access. `index` must be greater than or equal to `startIndex` and less than `endIndex`.
## Overview

The following example uses indexed subscripting to update an array’s second element. After assigning the new value (`"Butler"`) at a specific position, that value is immediately available at that same position.
```swift
var streets = ["Adams", "Bryant", "Channing", "Douglas", "Evarts"]
streets[1] = "Butler"
print(streets[1])
// Prints "Butler"
```

Reading an element from an array is O(1). Writing is O(1) unless the array’s storage is shared with another array or uses a bridged `NSArray` instance as its storage, in which case writing is O(*n*), where *n* is the length of the array.
## Accessing Elements

- [first](https://docs.swift.org/latest/documentation/swift/array/first)
- [last](https://docs.swift.org/latest/documentation/swift/array/last)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-53fvb)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-3kwny)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-4h7rl)
- [subscript(\_:)](https://docs.swift.org/latest/documentation/swift/array/subscript(_:)-3pmfg)
- [randomElement()](https://docs.swift.org/latest/documentation/swift/array/randomelement())
- [randomElement(using:)](https://docs.swift.org/latest/documentation/swift/array/randomelement(using:))