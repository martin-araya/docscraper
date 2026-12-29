
# remove(\_:)

Removes the specified element from the set.
```swift
@discardableResult mutating func remove(_ member: Element) -> Element?
```

## Parameters

The element to remove from the set.
## Return Value

The value of the `member` parameter if it was a member of the set; otherwise, `nil`.
## Discussion

This example removes the element `"sugar"` from a set of ingredients.
```swift
var ingredients: Set = ["cocoa beans", "sugar", "cocoa butter", "salt"]
let toRemove = "sugar"
if let removed = ingredients.remove(toRemove) {
    print("The recipe is now \(removed)-free.")
}
// Prints "The recipe is now sugar-free."
```

## Removing Elements

- [filter(\_:)](https://docs.swift.org/latest/documentation/swift/set/filter(_:))
- [remove(\_:)](https://docs.swift.org/latest/documentation/swift/set/remove(_:)-4d3i1)
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/set/removefirst())
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/set/remove(at:))
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/set/removeall(keepingcapacity:))