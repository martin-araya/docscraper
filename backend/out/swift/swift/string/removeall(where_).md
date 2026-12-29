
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
## Removing Substrings

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:))
- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:)-5g0wm)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/string/removeall(keepingcapacity:))
- [removeFirst()](https://docs.swift.org/latest/documentation/swift/string/removefirst())
- [removeFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/removefirst(_:))
- [removeLast()](https://docs.swift.org/latest/documentation/swift/string/removelast())
- [removeLast(\_:)](https://docs.swift.org/latest/documentation/swift/string/removelast(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:))
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-8maxn)
- [removeSubrange(\_:)](https://docs.swift.org/latest/documentation/swift/string/removesubrange(_:)-9twng)
- [drop(while:)](https://docs.swift.org/latest/documentation/swift/string/drop(while:))
- [dropFirst(\_:)](https://docs.swift.org/latest/documentation/swift/string/dropfirst(_:))
- [dropLast(\_:)](https://docs.swift.org/latest/documentation/swift/string/droplast(_:))
- [popLast()](https://docs.swift.org/latest/documentation/swift/string/poplast())