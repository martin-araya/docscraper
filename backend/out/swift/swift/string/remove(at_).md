
# remove(at:)

Removes and returns the character at the specified position.
```swift
@discardableResult mutating func remove(at i: Index) -> Character
```

## Parameters

The position of the character to remove. `i` must be a valid index of the string that is not equal to the string’s end index.
## Return Value

The character that was removed.
## Discussion

All the elements following `i` are moved to close the gap. This example removes the hyphen from the middle of a string.
```swift
var nonempty = "non-empty"
if let i = nonempty.firstIndex(of: "-") {
    nonempty.remove(at: i)
}
print(nonempty)
// Prints "nonempty"
```

Calling this method invalidates any existing indices for use with this string.
## Removing Substrings

- [remove(at:)](https://docs.swift.org/latest/documentation/swift/string/remove(at:)-5g0wm)
- [removeAll(keepingCapacity:)](https://docs.swift.org/latest/documentation/swift/string/removeall(keepingcapacity:))
- [removeAll(where:)](https://docs.swift.org/latest/documentation/swift/string/removeall(where:))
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