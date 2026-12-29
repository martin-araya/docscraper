
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD32<Float>, highHalf: SIMD32<Float>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD64<Float>()
for i in 0..<32 {
  result[i] = lowHalf[i]
  result[32+i] = highHalf[i]
}
```