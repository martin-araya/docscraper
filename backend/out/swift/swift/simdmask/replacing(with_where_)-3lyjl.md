
# replacing(with:where:)

Returns a copy of this vector, with elements `other` in the lanes where `mask` is `true`.
```swift
func replacing(with other: Scalar, where mask: SIMDMask<MaskStorage>) -> Self
```

## Discussion

Equivalent to:
```swift
var result = Self()
for i in indices {
  result[i] = mask[i] ? other : self[i]
}
```