
# DecodingError.typeMismatch(\_:\_:)

An indication that a value of the given type could not be decoded because it did not match the type of what was found in the encoded payload.
```swift
case typeMismatch(Any.Type, Context)
```

## Discussion

As associated values, this case contains the attempted type and context for debugging.