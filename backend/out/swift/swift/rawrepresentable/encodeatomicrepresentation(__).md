
# encodeAtomicRepresentation(\_:)

Destroys a value of `Self` and prepares an `AtomicRepresentation` storage type to be used for atomic operations.
```swift
static func encodeAtomicRepresentation(_ value: consuming Self) -> RawValue.AtomicRepresentation
```

## Parameters

A valid instance of `Self` that’s about to be destroyed to encode an instance of its `AtomicRepresentation`.
## Return Value

The newly encoded `AtomicRepresentation` storage.
## Discussion

This is not an atomic operation. This simply encodes the logical type `Self` into its storage representation suitable for atomic operations, `AtomicRepresentation`.