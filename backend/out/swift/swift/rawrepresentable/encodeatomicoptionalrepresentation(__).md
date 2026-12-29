
# encodeAtomicOptionalRepresentation(\_:)

Destroys a value of `Self` and prepares an `AtomicOptionalRepresentation` storage type to be used for atomic operations on `Optional`.
```swift
static func encodeAtomicOptionalRepresentation(_ value: consuming Self?) -> RawValue.AtomicOptionalRepresentation
```

## Parameters

An optional instance of `Self` that’s about to be destroyed to encode an instance of its `AtomicOptionalRepresentation`.
## Return Value

The newly encoded `AtomicOptionalRepresentation` storage.
## Discussion

This is not an atomic operation. This simply encodes the logical type `Self` into its storage representation suitable for atomic operations, `AtomicOptionalRepresentation`.