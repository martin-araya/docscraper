
# next(isolation:)

Asynchronously advances to the next element and returns it, or ends the sequence if there is no next element.
```swift
mutating func next(isolation actor: isolated (any Actor)?) async throws(Failure) -> Element?
```

## Return Value

The next element, if it exists, or `nil` to signal the end of the sequence.