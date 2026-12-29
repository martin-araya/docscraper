
# MaskStorage

The mask type resulting from pointwise comparisons of this vector type.
```swift
associatedtype MaskStorage : SIMD where Self.MaskStorage.Scalar : FixedWidthInteger, Self.MaskStorage.Scalar : SignedInteger
```