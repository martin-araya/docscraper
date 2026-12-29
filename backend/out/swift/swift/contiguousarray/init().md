
# init()

Creates a new, empty array.
```swift
init()
```

## Discussion

This is equivalent to initializing with an empty array literal. For example:
```swift
var emptyArray = Array<Int>()
print(emptyArray.isEmpty)
// Prints "true"

emptyArray = []
print(emptyArray.isEmpty)
// Prints "true"
```