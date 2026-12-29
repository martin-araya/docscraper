
# decodeReturnType()

Attempt to decode the known return type of the distributed invocation.
```swift
mutating func decodeReturnType() throws -> Any.Type?
```

## Discussion

It is legal to implement this by returning `nil`, and then the system will take the concrete return type from the located function signature.