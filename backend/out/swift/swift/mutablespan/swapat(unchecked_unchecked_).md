
# swapAt(unchecked:unchecked:)

Exchange the elements at the two given indices.
```swift
@lifetime(self: copy self) mutating func swapAt(unchecked i: Index, unchecked j: Index)
```

## Parameters

A valid index into this span.
A valid index into this span.
## Discussion

This function does not validate `i` or `j`; this is an unsafe operation.