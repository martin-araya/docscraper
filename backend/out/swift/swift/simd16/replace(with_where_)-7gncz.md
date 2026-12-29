
# replace(with:where:)

Replaces elements of this vector with elements of `other` in the lanes where `mask` is `true`.
```swift
mutating func replace(with other: Self, where mask: SIMDMask<Self.MaskStorage>)
```

## Discussion

Equivalent to:
```swift
for i in indices {
  if mask[i] { self[i] = other[i] }
}
```