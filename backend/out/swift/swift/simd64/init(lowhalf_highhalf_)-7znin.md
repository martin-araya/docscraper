
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD32<Float16>, highHalf: SIMD32<Float16>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD64<Float16>()
for i in 0..<32 {
  result[i] = lowHalf[i]
  result[32+i] = highHalf[i]
}
```