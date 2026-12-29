
# removeAll(where:)

Removes all the elements that satisfy the given predicate.
```swift
mutating func removeAll(where shouldBeRemoved: (Element) throws -> Bool) rethrows
```

## Parameters

A closure that takes an element of the sequence as its argument and returns a Boolean value indicating whether the element should be removed from the collection.
## Discussion

Use this method to remove every element in a collection that meets particular criteria. The order of the remaining elements is preserved. This example removes all the vowels from a string:
```swift
var phrase = "The rain in Spain stays mainly in the plain."

let vowels: Set<Character> = ["a", "e", "i", "o", "u"]
phrase.removeAll(where: { vowels.contains($0) })
// phrase == "Th rn n Spn stys mnly n th pln."
```

O(*n*), where *n* is the length of the collection.
## Removing Elements

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/array/remove(at:))
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/array/removefirst())
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/array/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/array/removelast())
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/array/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-8may1)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/array/removesubrange(_:)-9twou)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/array/removeall(keepingcapacity:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/array/poplast())