
# min

The minimum representable integer in this type.
```swift
static var min: Self { get }
```

## Discussion

For signed integer types, this value is `` -(2 ** (bitWidth - 1)) ``, where `**` is exponentiation.