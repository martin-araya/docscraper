
# toggle()

Toggles the Boolean variable’s value.
```swift
mutating func toggle()
```

## Discussion

Use this method to toggle a Boolean value from `true` to `false` or from `false` to `true`.
```swift
var bools = [true, false]

bools[0].toggle()
// bools == [false, false]
```

## Transforming a Boolean

- [!(\_:)](https://docs.swift.org/latest/documentation/swift/bool/!(_:))
- [||(\_:\_:)](https://docs.swift.org/latest/documentation/swift/bool/__(_:_:))
- [&&(\_:\_:)](https://docs.swift.org/latest/documentation/swift/bool/&&(_:_:))