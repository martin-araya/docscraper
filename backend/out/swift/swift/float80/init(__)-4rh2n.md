
# init(\_:)

Creates a new instance that approximates the given value.
```swift
init(_ other: Double)
```

## Parameters

The value to use for the new instance.
## Discussion

The value of `other` is rounded to a representable value, if necessary. A NaN passed as `other` results in another NaN, with a signaling NaN value converted to quiet NaN.
```swift
let x: Double = 21.25
let y = Float80(x)
// y == 21.25

let z = Float80(Double.nan)
// z.isNaN == true
```