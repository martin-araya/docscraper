
# contains(\_:)

Returns a Boolean value indicating whether the given value is contained by the ranges in the range set.
```swift
func contains(_ value: Bound) -> Bool
```

## Parameters

The value to look for in the range set.
## Return Value

`true` if `value` is contained by a range in the range set; otherwise, `false`.
## Discussion

O(log *n*), where *n* is the number of ranges in the range set.