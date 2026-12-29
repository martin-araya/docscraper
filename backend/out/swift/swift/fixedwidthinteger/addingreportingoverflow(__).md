
# addingReportingOverflow(\_:)

Returns the sum of this value and the given value, along with a Boolean value indicating whether overflow occurred in the operation.
```swift
func addingReportingOverflow(_ rhs: Self) -> (partialValue: Self, overflow: Bool)
```

## Parameters

The value to add to this value.
## Return Value

A tuple containing the result of the addition along with a Boolean value indicating whether overflow occurred. If the `overflow` component is `false`, the `partialValue` component contains the entire sum. If the `overflow` component is `true`, an overflow occurred and the `partialValue` component contains the truncated sum of this value and `rhs`.