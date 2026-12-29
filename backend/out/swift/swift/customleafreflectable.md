
# CustomLeafReflectable

A type that explicitly supplies its own mirror, but whose descendant classes are not represented in the mirror unless they also override `customMirror`.
```swift
protocol CustomLeafReflectable : CustomReflectable
```

## Inherits From

[CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable)
## Customizing Your Type’s Reflection

- [CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable)
- [CustomPlaygroundDisplayConvertible](https://docs.swift.org/latest/documentation/swift/customplaygrounddisplayconvertible)
- [PlaygroundQuickLook](https://docs.swift.org/latest/documentation/swift/playgroundquicklook)
- [DebugDescription()](https://docs.swift.org/latest/documentation/swift/debugdescription())