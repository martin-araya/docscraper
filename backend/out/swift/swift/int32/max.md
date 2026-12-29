
# max

The maximum representable integer in this type.
```swift
static var max: Self { get }
```

## Discussion

For signed integer types, this value is `` (2 ** (bitWidth - 1)) - 1 ``, where `**` is exponentiation.