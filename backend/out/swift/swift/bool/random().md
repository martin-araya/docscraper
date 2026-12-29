
# random()

Returns a random Boolean value.
```swift
static func random() -> Bool
```

## Return Value

Either `true` or `false`, randomly chosen with equal probability.
## Discussion

This method returns `true` and `false` with equal probability.
```swift
let flippedHeads = Bool.random()
if flippedHeads {
    print("Heads, you win!")
} else {
    print("Maybe another try?")
}
```

This method is equivalent to calling `Bool.random(using:)`, passing in the system’s default random generator.
## Creating a Random Value

- [random(using:)](https://docs.swift.org/latest/documentation/swift/bool/random(using:))