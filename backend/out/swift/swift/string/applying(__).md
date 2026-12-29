
# applying(\_:)

Applies the given difference to this collection.
```swift
func applying(_ difference: CollectionDifference<Element>) -> Self?
```

## Parameters

The difference to be applied.
## Return Value

An instance representing the state of the receiver with the difference applied, or `nil` if the difference is incompatible with the receiver’s state.
## Discussion

O(*n* + *c*), where *n* is `self.count` and *c* is the number of changes contained by the parameter.
## Creating and Applying Differences

- [difference(from:)](https://docs.swift.org/latest/documentation/swift/string/difference(from:))
- [difference(from:by:)](https://docs.swift.org/latest/documentation/swift/string/difference(from:by:))