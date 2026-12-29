
# decodeErrorType()

Decode the specific error type that the distributed invocation target has recorded. Currently this effectively can only ever be `Error.self`.
```swift
mutating func decodeErrorType() throws -> Any.Type?
```

## Discussion

If the target known to not be throwing, or no error type was recorded, the method should return `nil`.