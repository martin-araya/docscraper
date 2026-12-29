
# next()

Returns a value from a uniform, independent distribution of binary data.
```swift
mutating func next() -> UInt64
```

## Return Value

An unsigned 64-bit random value.
## Discussion

Use this method when you need random binary data to generate another value. If you need an integer value within a specific range, use the static `random(in:using:)` method on that integer type instead of this method.
## Generating Random Binary Data

- [next(upperBound:)](https://docs.swift.org/latest/documentation/swift/randomnumbergenerator/next(upperbound:))