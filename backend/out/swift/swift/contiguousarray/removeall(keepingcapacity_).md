
# removeAll(keepingCapacity:)

Removes all elements from the array.
```swift
mutating func removeAll(keepingCapacity keepCapacity: Bool = false)
```

## Parameters

Pass `true` to keep the existing capacity of the array after removing its elements. The default value is `false`.
## Discussion

O(*n*), where *n* is the length of the array.