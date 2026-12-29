
# attoseconds

The number of attoseconds represented by this `Duration`.
```swift
var attoseconds: Int128 { get }
```

## Discussion

This property provides direct access to the underlying number of attoseconds that the current `Duration` represents.
```swift
let d = Duration.seconds(1)
print(d.attoseconds) // 1_000_000_000_000_000_000
```