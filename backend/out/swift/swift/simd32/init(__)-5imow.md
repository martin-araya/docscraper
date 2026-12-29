
# init(\_:)

Creates a new vector from the given vector of floating-point values.
```swift
init<Other>(_ other: SIMD32<Other>) where Other : BinaryFloatingPoint, Other : SIMDScalar
```

## Parameters

The vector to convert.