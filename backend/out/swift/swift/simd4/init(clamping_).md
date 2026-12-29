
# init(clamping:)

Creates a new vector from the given vector, clamping the values of the given vector’s elements if necessary.
```swift
init<Other>(clamping other: SIMD4<Other>) where Other : FixedWidthInteger, Other : SIMDScalar
```

## Parameters

The vector to convert.