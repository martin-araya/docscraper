
# joined(separator:)

Returns a new string by concatenating the elements of the sequence, adding the given separator between each element.
```swift
func joined(separator: String = "") -> String
```

## Parameters

A string to insert between each of the elements in this sequence. The default separator is an empty string.
## Return Value

A single, concatenated string.
## Discussion

The following example shows how an array of strings can be joined to a single, comma-separated string:
```swift
let cast = ["Vivien", "Marlon", "Kim", "Karl"]
let list = cast.joined(separator: ", ")
print(list)
// Prints "Vivien, Marlon, Kim, Karl"
```

## Splitting and Joining Elements

- [split(separator:maxSplits:omittingEmptySubsequences:)](https://docs.swift.org/latest/documentation/swift/array/split(separator:maxsplits:omittingemptysubsequences:)-3dgmv)
- [split(maxSplits:omittingEmptySubsequences:whereSeparator:)](https://docs.swift.org/latest/documentation/swift/array/split(maxsplits:omittingemptysubsequences:whereseparator:))
- [joined()](https://docs.swift.org/latest/documentation/swift/array/joined())
- [joined(separator:)](https://docs.swift.org/latest/documentation/swift/array/joined(separator:)-7uber)
- [joined(separator:)](https://docs.swift.org/latest/documentation/swift/array/joined(separator:)-1ckod)