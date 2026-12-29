
# init(nan:signaling:)

Creates a NaN (“not a number”) value with the specified payload.
```swift
init(nan payload: RawSignificand, signaling: Bool)
```

## Parameters

The payload to use for the new NaN value.
Pass `true` to create a signaling NaN or `false` to create a quiet NaN.
## Discussion

NaN values compare not equal to every value, including themselves. Most operations with a NaN operand produce a NaN result. Don’t use the equal-to operator (`==`) to test whether a value is NaN. Instead, use the value’s `isNaN` property.
```swift
let x = Float80(nan: 0, signaling: false)
print(x == .nan)
// Prints "false"
print(x.isNaN)
// Prints "true"
```