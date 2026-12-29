
# init(nilLiteral:)

Creates an instance initialized with `nil`.
```swift
@lifetime(immortal) init(nilLiteral: ())
```

## Discussion

Do not call this initializer directly. It is used by the compiler when you initialize an `Optional` instance with a `nil` literal. For example:
```swift
var i: Index? = nil
```

In this example, the assignment to the `i` variable calls this initializer behind the scenes.
## Creating a Nil Value

- [Optional.none](https://docs.swift.org/latest/documentation/swift/optional/none)