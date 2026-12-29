
# recordGenericSubstitution(\_:)

The arguments must be encoded order-preserving, and once `decodeGenericSubstitutions` is called, the substitutions must be returned in the same order in which they were recorded.
```swift
mutating func recordGenericSubstitution<T>(_ type: T.Type) throws
```

## Parameters

A generic substitution type to be recorded for this invocation.