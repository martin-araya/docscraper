
# init(clamping:)

Creates a new vector from the given vector, clamping the values of the given vector’s elements if necessary.
```swift
init<Other>(clamping other: SIMD32<Other>) where Other : FixedWidthInteger, Other : SIMDScalar
```

## Parameters

The vector to convert.