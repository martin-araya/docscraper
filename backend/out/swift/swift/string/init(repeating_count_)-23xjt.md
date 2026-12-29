
# init(repeating:count:)

Creates a new string representing the given string repeated the specified number of times.
```swift
init(repeating repeatedValue: String, count: Int)
```

## Parameters

The string to repeat.
The number of times to repeat `repeatedValue` in the resulting string.
## Discussion

For example, you can use this initializer to create a string with ten `"ab"` strings in a row.
```swift
let s = String(repeating: "ab", count: 10)
print(s)
// Prints "abababababababababab"
```

## Creating a String

- [init()](https://docs.swift.org/latest/documentation/swift/string/init())
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8v3fo)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-8og6g)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-1ip93)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-50pwi)
- [init(\_:)](https://docs.swift.org/latest/documentation/swift/string/init(_:)-14lv5)
- [init(repeating:count:)](https://docs.swift.org/latest/documentation/swift/string/init(repeating:count:)-11bpi)
- [init(unsafeUninitializedCapacity:initializingUTF8With:)](https://docs.swift.org/latest/documentation/swift/string/init(unsafeuninitializedcapacity:initializingutf8with:))