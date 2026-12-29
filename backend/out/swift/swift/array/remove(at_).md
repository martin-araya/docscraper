
# remove(at:)

Removes and returns the element at the specified position.
```swift
@discardableResult mutating func remove(at index: Int) -> Element
```

## Parameters

The position of the element to remove. `index` must be a valid index of the array.
## Return Value

The element at the specified index.
## Discussion

All the elements following the specified position are moved up to close the gap.
```swift
var measurements: [Double] = [1.1, 1.5, 2.9, 1.2, 1.5, 1.3, 1.2]
let removed = measurements.remove(at: 2)
print(measurements)
// Prints "[1.1, 1.5, 1.2, 1.5, 1.3, 1.2]"
```

O(*n*), where *n* is the length of the array.
## Removing Elements

- [removeFirst()](https://docs.swift.org/latest/documentation/swift/array/removefirst())
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/array/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/array/removelast())
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/array/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-8may1)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-9twou)
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/array/removeall(where:)-5k61r)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/array/removeall(keepingcapacity:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/array/poplast())