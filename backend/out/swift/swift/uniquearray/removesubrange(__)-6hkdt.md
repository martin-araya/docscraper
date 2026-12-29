
# removeSubrange(\_:)

Removes the specified subrange of elements from the array.
```swift
mutating func removeSubrange(_ bounds: some RangeExpression<Int>)
```

## Parameters

The subrange of the array to remove. The bounds of the range must be valid indices of the array.
## Discussion

O(`self.count`)