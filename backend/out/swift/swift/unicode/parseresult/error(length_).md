
# Unicode.ParseResult.error(length:)

An encoding error was detected.
```swift
case error(length: Int)
```

## Discussion

`length` is the number of underlying code units consumed by this error, guaranteed to be greater than 0.