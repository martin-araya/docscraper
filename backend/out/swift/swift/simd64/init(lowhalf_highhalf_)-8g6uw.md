
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD32<Double>, highHalf: SIMD32<Double>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD64<Double>()
for i in 0..<32 {
  result[i] = lowHalf[i]
  result[32+i] = highHalf[i]
}
```