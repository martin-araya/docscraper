
# swapAt(\_:\_:)

Exchanges the values at the specified indices of the buffer.
```swift
func swapAt(_ i: Int, _ j: Int)
```

## Parameters

The index of the first value to swap.
The index of the second value to swap.
## Discussion

Both parameters must be valid indices of the buffer, and not equal to `endIndex`. Passing the same index as both `i` and `j` has no effect.