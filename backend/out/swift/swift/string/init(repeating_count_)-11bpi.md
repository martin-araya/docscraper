
# init(repeating:count:)

Creates a string representing the given character repeated the specified number of times.
```swift
init(repeating repeatedValue: Character, count: Int)
```

## Parameters

The character to repeat.
The number of times to repeat `repeatedValue` in the resulting string.
## Discussion

For example, use this initializer to create a string with ten `"0"` characters in a row.
```swift
let zeroes = String(repeating: "0" as Character, count: 10)
print(zeroes)
// Prints "0000000000"
```

## Creating a String

- [init()](https://docs.swift.org/latest/documentation/swift/string/init())
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8v3fo)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8og6g)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-1ip93)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-50pwi)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-14lv5)
- [init(repeating:count:)](https://docs.swift.org/latest/documentation/swift/string/init(repeating:count:)-23xjt)
- [init(unsafeUninitializedCapacity:initializingUTF8With:)](https://docs.swift.org/latest/documentation/swift/string/init(unsafeuninitializedcapacity:initializingutf8with:))