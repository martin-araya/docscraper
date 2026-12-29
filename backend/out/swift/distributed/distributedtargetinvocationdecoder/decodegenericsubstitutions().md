
# decodeGenericSubstitutions()

Decode all generic substitutions that were recorded for this invocation.
```swift
mutating func decodeGenericSubstitutions() throws -> [Any.Type]
```

## Return Value

Array of all generic substitutions necessary to execute this invocation target.
## Discussion

The values retrieved from here must be in the same order as they were recorded by [recordGenericSubstitution(\_:)](https://docs.swift.org/latest/documentation/distributed/distributedtargetinvocationencoder/recordgenericsubstitution(_:)).
If decoding substitutions fails.