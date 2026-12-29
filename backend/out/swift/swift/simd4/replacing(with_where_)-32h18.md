
# replacing(with:where:)

Returns a copy of this vector, with elements replaced by elements of `other` in the lanes where `mask` is `true`.
```swift
func replacing(with other: Self, where mask: SIMDMask<Self.MaskStorage>) -> Self
```

## Discussion

Equivalent to:
```swift
var result = Self()
for i in indices {
  result[i] = mask[i] ? other[i] : self[i]
}
```