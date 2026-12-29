
# removeSubrange(\_:)

Removes the specified subrange of elements from the array.
```swift
mutating func removeSubrange(_ bounds: Range<Int>)
```

## Parameters

The subrange of the array to remove. The bounds of the range must be valid indices of the array.
## Discussion

All the elements following the specified subrange are moved to close the resulting gap.
O(`self.count`)