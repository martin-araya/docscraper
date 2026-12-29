
# init(\_:)

Creates a new string containing the characters in the given sequence.
```swift
init<S>(_ other: S) where S : LosslessStringConvertible, S : Sequence, S.Element == Character
```

## Parameters

A string instance or another sequence of characters.
## Discussion

You can use this initializer to create a new string from the result of one or more collection operations on a string’s characters. For example:
```swift
let str = "The rain in Spain stays mainly in the plain."

let vowels: Set<Character> = ["a", "e", "i", "o", "u"]
let disemvoweled = String(str.lazy.filter { !vowels.contains($0) })

print(disemvoweled)
// Prints "Th rn n Spn stys mnly n th pln."
```

## Creating a String

- [init()](https://docs.swift.org/latest/documentation/swift/string/init())
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8v3fo)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8og6g)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-1ip93)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-14lv5)
- [init(repeating:count:)](https://docs.swift.org/latest/documentation/swift/string/init(repeating:count:)-23xjt)
- [init(repeating:count:)](https://docs.swift.org/latest/documentation/swift/string/init(repeating:count:)-11bpi)
- [init(unsafeUninitializedCapacity:initializingUTF8With:)](https://docs.swift.org/latest/documentation/swift/string/init(unsafeuninitializedcapacity:initializingutf8with:))