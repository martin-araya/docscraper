
# init(exactly:)

Creates a new instance initialized to the given value, if it can be represented without rounding.
```swift
init?(exactly other: Float16)
```

## Parameters

The value to use for the new instance.
## Discussion

If `other` can’t be represented as an instance of `Float16` without rounding, the result of this initializer is `nil`. In particular, passing NaN as `other` always results in `nil`.
```swift
let x: Float16 = 21.25
let y = Float16(exactly: x)
// y == Optional.some(21.25)

let z = Float16(exactly: Float16.nan)
// z == nil
```