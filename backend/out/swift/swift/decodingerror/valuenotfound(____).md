
# DecodingError.valueNotFound(\_:\_:)

An indication that a non-optional value of the given type was expected, but a null value was found.
```swift
case valueNotFound(Any.Type, Context)
```

## Discussion

As associated values, this case contains the attempted type and context for debugging.